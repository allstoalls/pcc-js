# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5 = False
def fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, local_t2p_l29_4c5d1997b2_0):
    "Generated function: fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5"
    global _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5 = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.get()
                local_t2p_l30_f4b3324412_2 = value_2
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l29_4c5d1997b2_0.get()
                state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l30_f4b3324412_2
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5 = False
def fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1):
    "Generated function: fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5"
    global _linked_fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5, unit_232313f05355, unit_3d0c4d3b503e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5 = True
    with state._heap.frame(state, (local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l204_5d2babe075_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                value_6 = value_5 != ""
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l203_4e0e49947a_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l204_5d2babe075_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_materializeGlobalProperty_8732d4d5f1(state, value_8, value_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l204_5d2babe075_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                value_15 = value_14 != ""
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l204_5d2babe075_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
                        value_19 = value_18 + " needs its original builtin value protocol"
                        value_20 = "t2p: " + value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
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
                value_23 = local_t2p_l203_4e0e49947a_0.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                value_26 = _storage._copy_1ace6f09ebc9cd(value_25, False)
                local_t2p_l205_1523613f66_26 = value_26
                _roots.scopes[-1].append(local_t2p_l205_1523613f66_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l205_1523613f66_26
                value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                value_30 = value_29 == 31
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l204_5d2babe075_1.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34.tag
                    value_36 = value_35 == 4
                    value_31 = value_36
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l203_4e0e49947a_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l204_5d2babe075_1.get()
                        _stmt_stack[-1].append(value_39)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        _stmt_stack[-1].append(value_41)
                        if value_41.tag != 4:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_argumentAlias_30280____2c267c29cc(state, value_38, value_43)
                        local_t2p_l206_5d7f623191_44 = value_44
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l206_5d7f623191_44
                        value_47 = value_46 >= 0.0
                        if value_47:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l205_1523613f66_26
                                if value_48.tag != 31:
                                    raise PortableFault(1, None)
                                value_49 = value_48.cells[0].get()
                                _stmt_stack[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l206_5d7f623191_44
                                value_52 = value_51
                                if math.isnan(value_52):
                                    value_52 = 0
                                elif math.isinf(value_52):
                                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                else:
                                    value_52 = int(value_52)
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                if value_53 < 0 or value_53 >= len(value_50.cells):
                                    raise PortableFault(1, None)
                                value_54 = value_50.cells[value_53].get()
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.invoke()
                                _stmt_stack[-1].append(value_57)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_58 = local_t2p_l204_5d2babe075_1.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                _roots.operands[0].append(value_60)
                return value_60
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

_linked_fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1 = False
def fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1(state, local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1, local_t2p_l321_fbd27d887b_2, local_t2p_l322_de35ee4485_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1"
    global _linked_fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1 = True
    with state._heap.frame(state, (local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1, local_t2p_l321_fbd27d887b_2, local_t2p_l322_de35ee4485_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l319_55f9447d0a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l320_011cf9de93_1.get()
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l321_fbd27d887b_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l322_de35ee4485_3.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_6, value_10, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631 = False
def fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631(state, local_t2p_l488_78b76163f2_0):
    "Generated function: fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631"
    global _linked_fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631, unit_3d0c4d3b503e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631 = True
    with state._heap.frame(state, (local_t2p_l488_78b76163f2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l489_42336b02b8_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l489_42336b02b8_2)
                    value_5 = value_4
                local_t2p_l490_58e23165ad_5 = value_5
                _roots.scopes[-1].append(local_t2p_l490_58e23165ad_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l488_78b76163f2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_8)
                local_t2p_l491_126243e8fb_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l492_e3178678e3_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l492_e3178678e3_10
                            value_13 = local_t2p_l491_126243e8fb_9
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
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l490_58e23165ad_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l488_78b76163f2_0.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l492_e3178678e3_10
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(value_22))
                                    value_24 = len(value_17.cells)
                                    value_17.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                                    if value_17.capacity != value_23:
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
                                value_25 = local_t2p_l492_e3178678e3_10
                                value_26 = value_25 + 1.0
                                local_t2p_l492_e3178678e3_10 = value_26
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
                value_27 = local_t2p_l490_58e23165ad_5
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f = False
def fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f(state, local_t2p_l496_5b2a6fdfe1_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f"
    global _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f = True
    with state._heap.frame(state, (local_t2p_l496_5b2a6fdfe1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l496_5b2a6fdfe1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = _Cell("get [Symbol.species]")
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(0.0)
                            _stmt_stack[-1].append(value_6)
                            def value_7():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_speciesThis_66874____2022d6508f(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_7()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_speciesThis_66874____2022d6508f, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_speciesThis_66874____2022d6508f), (state, ))
                            value_8 = _roots.keep(value_7())
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_5, value_6, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l497_ae6655a79d_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l497_ae6655a79d_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_12 = None
                            try:
                                value_14 = local_t2p_l496_5b2a6fdfe1_0.get()
                                if value_14.tag != 7:
                                    raise PortableFault(1, None)
                                value_15 = value_14._read(0)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_13 = value_16
                            except PortableFault as value_17:
                                value_12 = value_17
                                value_13 = None
                            value_18 = local_t2p_l497_ae6655a79d_10
                            if value_12 is not None:
                                raise value_12
                            value_13._cell(6).value = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l496_5b2a6fdfe1_0.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19.tag != 7:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("species")
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l497_ae6655a79d_10
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_27)
                            state._heap.poll()
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8(state, value_21, value_24, value_26, value_28, value_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7 = False
def fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, local_t2p_l696_cdc11a75b6_0, local_t2p_l697_7c5a81d2ed_1, local_t2p_l698_842daee19c_2):
    "Generated function: fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7"
    global _linked_fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7 = True
    with state._heap.frame(state, (local_t2p_l696_cdc11a75b6_0, local_t2p_l697_7c5a81d2ed_1, local_t2p_l698_842daee19c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l696_cdc11a75b6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l697_7c5a81d2ed_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l696_cdc11a75b6_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l697_7c5a81d2ed_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l698_842daee19c_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallMember_91346____9accf01a02(state, value_9, value_11, value_13, value_15)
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

_linked_fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42 = False
def fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, local_t2p_l783_2669cbf378_0, local_t2p_l784_c1f4f6aa18_1):
    "Generated function: fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42"
    global _linked_fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42 = True
    with state._heap.frame(state, (local_t2p_l783_2669cbf378_0, local_t2p_l784_c1f4f6aa18_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l785_e1d90031cb_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l785_e1d90031cb_3)
                    value_6 = value_5
                local_t2p_l786_6ad99cade3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l786_6ad99cade3_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_8 = local_t2p_l784_c1f4f6aa18_1.get()
                    local_t2p_l787_046bc2e8f1_8 = value_8
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l787_046bc2e8f1_8
                            value_11 = local_t2p_l783_2669cbf378_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l786_6ad99cade3_6
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l783_2669cbf378_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l787_046bc2e8f1_8
                                value_23 = value_22
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = value_19.capacity
                                try:
                                    value_19.cells.append(_Cell(value_25))
                                    value_27 = len(value_19.cells)
                                    value_19.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                                    if value_19.capacity != value_26:
                                        value_19.owner = object()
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
                                value_28 = local_t2p_l787_046bc2e8f1_8
                                value_29 = value_28 + 1.0
                                local_t2p_l787_046bc2e8f1_8 = value_29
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
                value_30 = local_t2p_l786_6ad99cade3_6
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_31)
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

_linked_fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa = False
def fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state):
    "Generated function: fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa"
    global _linked_fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("Error")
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Error")
                        _stmt_stack[-1].append(value_10)
                        def value_11():
                            def invoke(argument0, argument1):
                                return unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_11()
                            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = state.global_t2p_rt_core_ts_errorPrototype_103579____3349e0a73e.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23(state, value_10, value_15, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.value = value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = value_21.tag
                        value_23 = value_22 == 7
                        if value_23:
                            _stmt_stack.append([])
                            try:
                                value_24 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24.tag != 7:
                                    raise PortableFault(1, None)
                                value_25 = value_24._read(0)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell("captureStackTrace")
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("captureStackTrace")
                                _stmt_stack[-1].append(value_28)
                                def value_29():
                                    def invoke(argument0, argument1):
                                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24(state, _Cell(argument0), _Cell(argument1))
                                    def clone():
                                        return value_29()
                                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24), (state, ))
                                value_30 = _roots.keep(value_29())
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_28, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(True)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(True)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_26, value_27, value_33, value_34, value_35, value_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                                _stmt_stack[-1].append(value_38)
                                if value_38.tag != 7:
                                    raise PortableFault(1, None)
                                value_39 = value_38._read(0)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell("stackTraceLimit")
                                _stmt_stack[-1].append(value_41)
                                value_42 = 10.0
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                                _stmt_stack[-1].append(value_43)
                                state._heap.poll()
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(True)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(True)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(True)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_40, value_41, value_44, value_45, value_46, value_47)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_49 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                                _stmt_stack[-1].append(value_49)
                                if value_49.tag != 7:
                                    raise PortableFault(1, None)
                                value_50 = value_49._read(0)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell("Error")
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_51, value_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                _roots.operands[0].append(value_54)
                return value_54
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

_linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_114998__30afcaf57a = False
def fn_t2p_rt_core_ts_jsPlainGlobalSlot_114998__30afcaf57a(state, local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsPlainGlobalSlot_114998__30afcaf57a"
    global _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_114998__30afcaf57a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_114998__30afcaf57a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_114998__30afcaf57a = True
    with state._heap.frame(state, (local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l867_d5f4830ac0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l867_d5f4830ac0_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_1ace6f09ebc9cd(value_10, _roots.operands[-1])
                    value_12 = value_11 != 14
                    value_6 = value_12
                if value_6:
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
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l867_d5f4830ac0_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = value_14._read(0)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l868_2819ecb2dc_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_16, value_18)
                local_t2p_l869_068c6b426f_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l869_068c6b426f_19
                value_22 = value_21 >= 0.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l867_d5f4830ac0_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l869_068c6b426f_19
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
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[8].get() if value_33._addressed & (1 << 8) else value_33._fields[8])
                    value_35 = value_34 == ""
                    value_23 = value_35
                value_36 = value_23
                if value_23:
                    value_37 = local_t2p_l867_d5f4830ac0_0.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37.tag != 7:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(0)
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l869_068c6b426f_19
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_45 = value_41.cells[value_44].get()
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                    value_48 = not (value_47)
                    value_36 = value_48
                if value_36:
                    value_50 = local_t2p_l869_068c6b426f_19
                    value_49 = value_50
                else:
                    value_51 = -(1.0)
                    value_49 = value_51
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

_linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb = False
def fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, local_t2p_l950_7de07bd2bf_0, local_t2p_l951_11288e5c97_1, local_t2p_l952_472874aa9d_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb"
    global _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb, unit_232313f05355, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb = True
    with state._heap.frame(state, (local_t2p_l950_7de07bd2bf_0, local_t2p_l951_11288e5c97_1, local_t2p_l952_472874aa9d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l950_7de07bd2bf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Cannot define a property on a non-object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_9 = local_t2p_l951_11288e5c97_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 == 4
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l951_11288e5c97_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = value_13.tag
                    value_15 = value_14 == 6
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l950_7de07bd2bf_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17.tag != 7:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l951_11288e5c97_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l952_472874aa9d_2.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d(state, value_19, value_21, value_23)
                    value_16 = value_24
                if value_16:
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
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_25)
                state._heap.poll()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l953_200146000a_31 = value_31
                _roots.scopes[-1].append(local_t2p_l953_200146000a_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l953_200146000a_31
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("value")
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l952_472874aa9d_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l953_200146000a_31
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("writable")
                _stmt_stack[-1].append(value_41)
                value_42 = True
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                _stmt_stack[-1].append(value_43)
                state._heap.poll()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_40, value_41, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l953_200146000a_31
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("enumerable")
                _stmt_stack[-1].append(value_48)
                value_49 = True
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                state._heap.poll()
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l953_200146000a_31
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("configurable")
                _stmt_stack[-1].append(value_55)
                value_56 = True
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                _stmt_stack[-1].append(value_57)
                state._heap.poll()
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_54, value_55, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_60)
                state._heap.poll()
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l950_7de07bd2bf_0.get()
                        value_63 = _Cell(value_62)
                        value_64 = local_t2p_l951_11288e5c97_1.get()
                        value_65 = _Cell(value_64)
                        value_66 = local_t2p_l953_200146000a_31
                        value_67 = _Cell(value_66)
                        value_68 = _Vector([value_63, value_65, value_67], 3)
                        local_t2p_l954_f29885f9c6_68 = _roots.bind(_Cell(value_68))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l954_f29885f9c6_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0(state, value_61, value_72)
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

_linked_fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5 = False
def fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, local_t2p_l1028_479a90378c_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5"
    global _linked_fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5, unit_232313f05355, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5 = True
    with state._heap.frame(state, (local_t2p_l1028_479a90378c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1028_479a90378c_0.get()
                    value_3 = value_2.tag
                    local_t2p_l1029_2426763fb3_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1029_2426763fb3_3
                    value_6 = value_5 == 0
                    if value_6:
                        try:
                            return "undefined"
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l1029_2426763fb3_3
                            value_8 = value_7 == 1
                            if value_8:
                                try:
                                    return "null"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_9 = local_t2p_l1029_2426763fb3_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l1029_2426763fb3_3
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l1028_479a90378c_0.get()
                                                _stmt_stack[-1].append(value_12)
                                                if value_12.tag != 2:
                                                    raise PortableFault(1, None)
                                                value_13 = value_12._read(0)
                                                if value_13:
                                                    value_14 = "true"
                                                else:
                                                    value_14 = "false"
                                                raise _Return(value_14)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_11()
                                    else:
                                        def value_15():
                                            nonlocal local_t2p_l1029_2426763fb3_3
                                            with _roots.heap.statement_context:
                                                value_16 = local_t2p_l1029_2426763fb3_3
                                                value_17 = value_16 == 3
                                                if value_17:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_18 = local_t2p_l1028_479a90378c_0.get()
                                                                if value_18.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_19 = value_18._read(0)
                                                                local_t2p_l1030_27ce635381_19 = value_19
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_21 = local_t2p_l1030_27ce635381_19
                                                            value_22 = value_21 == 0.0
                                                            if value_22:
                                                                value_23 = "0"
                                                            else:
                                                                value_24 = local_t2p_l1030_27ce635381_19
                                                                value_25 = _roots.keep(_t2p_float_text(value_24, 64, "Decimal"))
                                                                value_23 = value_25
                                                            value_26 = _roots.keep(value_23)
                                                        value_27 = value_26 + ""
                                                        value_28 = "" + value_27
                                                        raise _Return(value_28)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l1029_2426763fb3_3
                                                        value_30 = value_29 == 5
                                                        if value_30:
                                                            with _roots.heap.statement_context:
                                                                value_31 = _Cell("t2p: an unpaired UTF-16 code unit cannot cross a scalar string boundary")
                                                                _stmt_stack[-1].append(value_31)
                                                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_31)
                                                                _stmt_stack[-1].append(value_32)
                                                            with _roots.heap.statement_context:
                                                                raise _Return("")
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_33 = local_t2p_l1029_2426763fb3_3
                                                                value_34 = value_33 == 4
                                                                if value_34:
                                                                    with _roots.heap.statement_context:
                                                                        value_35 = local_t2p_l1028_479a90378c_0.get()
                                                                        _stmt_stack[-1].append(value_35)
                                                                        if value_35.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_36 = value_35._read(0)
                                                                        raise _Return(value_36)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_37 = local_t2p_l1029_2426763fb3_3
                                                                        value_38 = value_37 == 8
                                                                        if value_38:
                                                                            with _roots.heap.statement_context:
                                                                                value_39 = local_t2p_l1028_479a90378c_0.get()
                                                                                _stmt_stack[-1].append(value_39)
                                                                                if value_39.tag != 8:
                                                                                    raise PortableFault(1, None)
                                                                                value_40 = value_39._read(0)
                                                                                raise _Return(value_40)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_41 = local_t2p_l1029_2426763fb3_3
                                                                                value_42 = value_41 == 6
                                                                                if value_42:
                                                                                    def value_43():
                                                                                        nonlocal local_t2p_l1029_2426763fb3_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_44 = _Cell("Cannot convert a Symbol value to a string")
                                                                                            _stmt_stack[-1].append(value_44)
                                                                                            value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_44)
                                                                                            _stmt_stack[-1].append(value_45)
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return("")
                                                                                    value_43()
                                                                                else:
                                                                                    def value_46():
                                                                                        nonlocal local_t2p_l1029_2426763fb3_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_47 = local_t2p_l1029_2426763fb3_3
                                                                                            value_48 = value_47 == 7
                                                                                            if value_48:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_49 = local_t2p_l1028_479a90378c_0.get()
                                                                                                    _stmt_stack[-1].append(value_49)
                                                                                                    value_50 = _Cell(value_49)
                                                                                                    _stmt_stack[-1].append(value_50)
                                                                                                    value_51 = _Cell("string")
                                                                                                    _stmt_stack[-1].append(value_51)
                                                                                                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_50, value_51)
                                                                                                    _stmt_stack[-1].append(value_52)
                                                                                                    value_53 = _Cell(value_52)
                                                                                                    _stmt_stack[-1].append(value_53)
                                                                                                    value_54 = fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_53)
                                                                                                    raise _Return(value_54)
                                                                                            else:
                                                                                                pass
                                                                                    value_46()
                                        value_15()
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

_linked_fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce = False
def fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce(state, local_t2p_l1086_57a3be4a1d_0, local_t2p_l1087_3316335c97_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce"
    global _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce = True
    with state._heap.frame(state, (local_t2p_l1086_57a3be4a1d_0, local_t2p_l1087_3316335c97_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1087_3316335c97_1.get()
                value_4 = local_t2p_l1087_3316335c97_1.get()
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
                value_7 = local_t2p_l1087_3316335c97_1.get()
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
                value_11 = local_t2p_l1087_3316335c97_1.get()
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
                value_15 = local_t2p_l1087_3316335c97_1.get()
                if 1.0 == 0.0:
                    value_16 = float('nan')
                else:
                    try:
                        value_16 = math.fmod(value_15, 1.0)
                    except ValueError:
                        value_16 = float('nan')
                local_t2p_l1088_6ec90a5108_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1088_6ec90a5108_16
                value_19 = value_18 < 0.0
                if value_19:
                    value_21 = local_t2p_l1087_3316335c97_1.get()
                    value_22 = local_t2p_l1088_6ec90a5108_16
                    value_23 = value_21 - value_22
                    value_24 = value_23 - 1.0
                    value_20 = value_24
                else:
                    value_25 = local_t2p_l1087_3316335c97_1.get()
                    value_26 = local_t2p_l1088_6ec90a5108_16
                    value_27 = value_25 - value_26
                    value_20 = value_27
                local_t2p_l1089_a8052eb324_27 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1089_a8052eb324_27
                value_30 = value_29 > 9007199254740992.0
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l1089_a8052eb324_27
                    value_33 = -(9007199254740992.0)
                    value_34 = value_32 < value_33
                    value_31 = value_34
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1086_57a3be4a1d_0.get()
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a(state, value_36)
                        local_t2p_l1090_04032e6ced_37 = value_37
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1090_04032e6ced_37
                        value_40 = local_t2p_l1087_3316335c97_1.get()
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
                        value_43 = local_t2p_l1090_04032e6ced_37
                        value_44 = local_t2p_l1087_3316335c97_1.get()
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
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_46)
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
                value_48 = local_t2p_l1086_57a3be4a1d_0.get()
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l1089_a8052eb324_27
                value_51 = value_50 == 0.0
                if value_51:
                    value_52 = 0.0
                else:
                    value_53 = local_t2p_l1089_a8052eb324_27
                    value_52 = value_53
                value_54 = value_52
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_56)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab(state, value_49, value_58)
                local_t2p_l1091_b2f5ec971b_59 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l1091_b2f5ec971b_59
                value_62 = value_61 != 0.0
                if value_62:
                    try:
                        value_63 = local_t2p_l1091_b2f5ec971b_59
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
                value_64 = local_t2p_l1088_6ec90a5108_16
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

_linked_fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e = False
def fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e(state, local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e"
    global _linked_fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e = True
    with state._heap.frame(state, (local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1096_5d05e007d6_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 4
                if value_5:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l1096_5d05e007d6_1.get()
                            _stmt_stack[-1].append(value_6)
                            if value_6.tag != 4:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f(state, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l1097_e0f447ecb2_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1097_e0f447ecb2_9)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1097_e0f447ecb2_9
                            value_12 = value_11.tag
                            value_13 = value_12 != 8
                            if value_13:
                                try:
                                    if 0.0 == 0.0:
                                        value_14 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_14 = 0.0 / 0.0
                                    return value_14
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
                            value_15 = local_t2p_l1095_baf5403672_0.get()
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1097_e0f447ecb2_9
                            if value_17.tag != 8:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab(state, value_16, value_19)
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
                value_21 = local_t2p_l1096_5d05e007d6_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = value_21.tag
                value_23 = value_22 == 6
                value_24 = value_23
                if not value_23:
                    value_25 = local_t2p_l1096_5d05e007d6_1.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = value_25.tag
                    value_27 = value_26 == 7
                    value_24 = value_27
                value_28 = value_24
                if not value_24:
                    value_29 = local_t2p_l1096_5d05e007d6_1.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    try:
                        if 0.0 == 0.0:
                            value_32 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_32 = 0.0 / 0.0
                        return value_32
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
                value_33 = local_t2p_l1095_baf5403672_0.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1096_5d05e007d6_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_36)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_core_ts_bigintCompareNumber_14205_cd3eba70ce(state, value_34, value_38)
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

_linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307 = False
def fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307(state, local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1):
    "Generated function: fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307"
    global _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307, unit_51fda80c043a, unit_524762336638, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307 = True
    with state._heap.frame(state, (local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1163_0385e4fdb4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6(state, value_4)
                local_t2p_l1164_4b9bf41520_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1164_4b9bf41520_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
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
                value_10 = local_t2p_l1162_e6a8369cc0_0.get()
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
                value_15 = local_t2p_l1164_4b9bf41520_5
                value_16 = value_14 + value_15
                local_t2p_l1165_8bd52573a1_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1165_8bd52573a1_16
                value_19 = value_18 + 63.0
                value_20 = local_t2p_l1165_8bd52573a1_16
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
                value_25 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f.get()
                value_26 = value_24 > value_25
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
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
                value_28 = local_t2p_l1162_e6a8369cc0_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1162_e6a8369cc0_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1164_4b9bf41520_5
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_31, value_39)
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

_linked_fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469 = False
def fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, local_t2p_l1220_2a7be5cfb2_0):
    "Generated function: fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469"
    global _linked_fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469 = True
    with state._heap.frame(state, (local_t2p_l1220_2a7be5cfb2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1220_2a7be5cfb2_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1221_e72ebc42ad_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1221_e72ebc42ad_5)
                    value_8 = value_7
                local_t2p_l1222_94c6521933_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l1223_4ef665522d_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1223_4ef665522d_10)
                    value_13 = value_12
                local_t2p_l1224_64b0c2da61_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1222_94c6521933_8.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                if 4.0 == 0.0:
                    value_20 = float('nan')
                else:
                    try:
                        value_20 = math.fmod(value_19, 4.0)
                    except ValueError:
                        value_20 = float('nan')
                value_21 = value_20 != 0.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: invalid code unit payload")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_22)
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
                        value_24 = local_t2p_l1224_64b0c2da61_13.get()
                        _roots.operands[0].append(value_24)
                        return value_24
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
                try:
                    local_t2p_l1225_5f46dc2204_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l1225_5f46dc2204_24
                            value_27 = local_t2p_l1222_94c6521933_8.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            try:
                                local_t2p_l1226_e7e65226d2_33 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l1227_ef2c531b43_34 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_36 = local_t2p_l1227_ef2c531b43_34
                                            value_37 = value_36 < 4.0
                                            value_38 = value_37
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_38:
                                            break
                                        try:
                                            def value_39():
                                                nonlocal local_t2p_l1225_5f46dc2204_24, local_t2p_l1226_e7e65226d2_33, local_t2p_l1227_ef2c531b43_34
                                                with _roots.heap.statement_context:
                                                    value_40 = local_t2p_l1222_94c6521933_8.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    if value_40 is None:
                                                        raise PortableFault(1, None)
                                                    value_41 = value_40.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l1225_5f46dc2204_24
                                                    value_43 = local_t2p_l1227_ef2c531b43_34
                                                    value_44 = value_42 + value_43
                                                    value_45 = value_44
                                                    if math.isnan(value_45):
                                                        value_45 = 0
                                                    elif math.isinf(value_45):
                                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                    else:
                                                        value_45 = int(value_45)
                                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                                    if value_46 < 0 or value_46 >= len(value_41.cells):
                                                        raise PortableFault(1, None)
                                                    value_47 = value_41.cells[value_46].get()
                                                    value_48 = _Cell(value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(16.0)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = fn_t2p_rt_core_ts_digitValue_370390____e83c267063(state, value_48, value_49)
                                                    local_t2p_l1228_8a8582b8d4_50 = value_50
                                                with _roots.heap.statement_context:
                                                    value_52 = local_t2p_l1228_8a8582b8d4_50
                                                    value_53 = value_52 < 0.0
                                                    if value_53:
                                                        with _roots.heap.statement_context:
                                                            value_54 = _Cell("t2p: invalid code unit digit")
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_54)
                                                            _stmt_stack[-1].append(value_55)
                                                        with _roots.heap.statement_context:
                                                            value_56 = local_t2p_l1224_64b0c2da61_13.get()
                                                            _stmt_stack[-1].append(value_56)
                                                            _roots.operands[0].append(value_56)
                                                            return (value_56,)
                                                    else:
                                                        pass
                                                try:
                                                    value_57 = local_t2p_l1226_e7e65226d2_33
                                                    value_58 = value_57 * 16.0
                                                    value_59 = local_t2p_l1228_8a8582b8d4_50
                                                    value_60 = value_58 + value_59
                                                    local_t2p_l1226_e7e65226d2_33 = value_60
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_39()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_61():
                                                nonlocal local_t2p_l1225_5f46dc2204_24, local_t2p_l1226_e7e65226d2_33, local_t2p_l1227_ef2c531b43_34
                                                try:
                                                    value_62 = local_t2p_l1227_ef2c531b43_34
                                                    value_63 = value_62 + 1.0
                                                    local_t2p_l1227_ef2c531b43_34 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_61()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l1224_64b0c2da61_13.get()
                                _stmt_stack[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l1226_e7e65226d2_33
                                value_67 = value_65.capacity
                                try:
                                    value_65.cells.append(_Cell(value_66))
                                    value_68 = len(value_65.cells)
                                    value_65.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                                    if value_65.capacity != value_67:
                                        value_65.owner = object()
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
                                value_69 = local_t2p_l1225_5f46dc2204_24
                                value_70 = value_69 + 4.0
                                local_t2p_l1225_5f46dc2204_24 = value_70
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
                value_71 = local_t2p_l1224_64b0c2da61_13.get()
                _roots.operands[0].append(value_71)
                return value_71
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

_linked_fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8 = False
def fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8(state, local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8"
    global _linked_fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8 = True
    with state._heap.frame(state, (local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1374_66dc219c2c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("trimStart")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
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

_linked_fn_t2p_rt_core_ts_caseRows_188033____055dee3518 = False
def fn_t2p_rt_core_ts_caseRows_188033____055dee3518(state, local_t2p_l1571_b53a56d587_0):
    "Generated function: fn_t2p_rt_core_ts_caseRows_188033____055dee3518"
    global _linked_fn_t2p_rt_core_ts_caseRows_188033____055dee3518, unit_716063a2aab9, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_caseRows_188033____055dee3518:
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_caseRows_188033____055dee3518 = True
    with state._heap.frame(state, (local_t2p_l1571_b53a56d587_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1571_b53a56d587_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_core_ts_uppercaseRows_187893____8ed1498a67.get()
                    _stmt_stack[-1].append(value_4)
                    value_3 = value_4
                else:
                    value_5 = state.global_t2p_rt_core_ts_lowercaseRows_187928____e331f0d905.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                local_t2p_l1572_4daf635c62_5 = value_3
                _roots.scopes[-1].append(local_t2p_l1572_4daf635c62_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1572_4daf635c62_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 != 0.0
                if value_12:
                    try:
                        value_13 = local_t2p_l1572_4daf635c62_5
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1571_b53a56d587_0.get()
                        if value_14:
                            value_16 = state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b.get()
                            value_15 = value_16
                        else:
                            value_17 = state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9.get()
                            value_15 = value_17
                        value_18 = value_15.encode('utf-16-le')
                        def value_19(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_20 = _roots.keep(value_19(value_18))
                        local_t2p_l1573_d074ebd4a5_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l1573_d074ebd4a5_20)
                    value_23 = value_22
                local_t2p_l1574_538c9becae_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1574_538c9becae_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1575_20a0f2bf0e_24 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1576_0335a5efcf_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l1576_0335a5efcf_25
                            value_28 = local_t2p_l1574_538c9becae_23
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 <= value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l1576_0335a5efcf_25
                                value_36 = local_t2p_l1574_538c9becae_23
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = len(value_37.cells)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                value_40 = float(value_39)
                                value_41 = value_35 == value_40
                                value_42 = value_41
                                if not value_41:
                                    value_43 = local_t2p_l1574_538c9becae_23
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1576_0335a5efcf_25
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
                                    value_49 = value_48 == 32.0
                                    value_42 = value_49
                                if value_42:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l1572_4daf635c62_5
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l1575_20a0f2bf0e_24
                                        value_53 = value_51.capacity
                                        try:
                                            value_51.cells.append(_Cell(value_52))
                                            value_54 = len(value_51.cells)
                                            value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                                            if value_51.capacity != value_53:
                                                value_51.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l1575_20a0f2bf0e_24 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l1575_20a0f2bf0e_24
                                        value_56 = value_55 * 36.0
                                        value_57 = local_t2p_l1574_538c9becae_23
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l1576_0335a5efcf_25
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
                                        value_63 = value_62 >= 97.0
                                        if value_63:
                                            value_65 = local_t2p_l1574_538c9becae_23
                                            if value_65 is None:
                                                raise PortableFault(1, None)
                                            value_66 = value_65.get()
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = local_t2p_l1576_0335a5efcf_25
                                            value_68 = value_67
                                            if math.isnan(value_68):
                                                value_68 = 0
                                            elif math.isinf(value_68):
                                                value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                            else:
                                                value_68 = int(value_68)
                                            value_69 = int(value_68) & ((1 << 64) - 1)
                                            if value_69 < 0 or value_69 >= len(value_66.cells):
                                                raise PortableFault(1, None)
                                            value_70 = value_66.cells[value_69].get()
                                            value_71 = value_70 - 87.0
                                            value_64 = value_71
                                        else:
                                            value_72 = local_t2p_l1574_538c9becae_23
                                            if value_72 is None:
                                                raise PortableFault(1, None)
                                            value_73 = value_72.get()
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = local_t2p_l1576_0335a5efcf_25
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
                                            value_78 = value_77 - 48.0
                                            value_64 = value_78
                                        value_79 = value_56 + value_64
                                        local_t2p_l1575_20a0f2bf0e_24 = value_79
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_80 = local_t2p_l1576_0335a5efcf_25
                                value_81 = value_80 + 1.0
                                local_t2p_l1576_0335a5efcf_25 = value_81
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
                value_82 = local_t2p_l1572_4daf635c62_5
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b = False
def fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b(state, local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1, local_t2p_l1746_0f8e5d6a4a_2, local_t2p_l1747_13cc937230_3, local_t2p_l1748_bf64237973_4) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b"
    global _linked_fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b = True
    with state._heap.frame(state, (local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1, local_t2p_l1746_0f8e5d6a4a_2, local_t2p_l1747_13cc937230_3, local_t2p_l1748_bf64237973_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l1745_aac493346b_1.get()
                local_t2p_l1749_56fde570e9_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1750_e488db930d_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l1750_e488db930d_7
                            value_10 = local_t2p_l1747_13cc937230_3.get()
                            value_11 = value_9 < value_10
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
                                    with _roots.heap.scope_context:
                                        try:
                                            value_13 = local_t2p_l1750_e488db930d_7
                                            local_t2p_l1751_5e65aafe8c_13 = value_13
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_15 = local_t2p_l1751_5e65aafe8c_13
                                        value_16 = value_15 == 0.0
                                        if value_16:
                                            value_17 = "0"
                                        else:
                                            value_18 = local_t2p_l1751_5e65aafe8c_13
                                            value_19 = _roots.keep(_t2p_float_text(value_18, 64, "Decimal"))
                                            value_17 = value_19
                                        value_20 = _roots.keep(value_17)
                                    value_21 = "" + value_20
                                    value_22 = value_21
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                    _stmt_stack[-1].append(value_23)
                                    state._heap.poll()
                                    local_t2p_l1752_a379a55461_23 = _roots.bind(_Cell(value_23))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_25 = local_t2p_l1746_0f8e5d6a4a_2.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l1752_a379a55461_23.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_26, value_28)
                                    if value_29:
                                        def value_30():
                                            nonlocal local_t2p_l1749_56fde570e9_6, local_t2p_l1750_e488db930d_7
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_31 = local_t2p_l1746_0f8e5d6a4a_2.get()
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = _Cell(value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = local_t2p_l1752_a379a55461_23.get()
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = _Cell(value_33)
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                                                    _stmt_stack[-1].append(value_35)
                                                    local_t2p_l1753_86c471d44f_35 = value_35
                                                    _roots.scopes[-1].append(local_t2p_l1753_86c471d44f_35)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_37 = local_t2p_l1748_bf64237973_4.get()
                                                    value_38 = value_37 > 0.0
                                                    value_39 = value_38
                                                    if value_38:
                                                        value_40 = local_t2p_l1753_86c471d44f_35
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_41)
                                                        value_39 = value_42
                                                    if value_39:
                                                        with _roots.heap.statement_context:
                                                            value_43 = local_t2p_l1744_8831f91762_0.get()
                                                            _stmt_stack[-1].append(value_43)
                                                            value_44 = _Cell(value_43)
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = local_t2p_l1749_56fde570e9_6
                                                            value_46 = _Cell(value_45)
                                                            _stmt_stack[-1].append(value_46)
                                                            value_47 = local_t2p_l1753_86c471d44f_35
                                                            value_48 = _Cell(value_47)
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = local_t2p_l1753_86c471d44f_35
                                                            value_50 = _Cell(value_49)
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_50)
                                                            value_52 = _Cell(value_51)
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = local_t2p_l1748_bf64237973_4.get()
                                                            value_54 = value_53 - 1.0
                                                            value_55 = _Cell(value_54)
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b(state, value_44, value_46, value_48, value_52, value_55)
                                                            local_t2p_l1749_56fde570e9_6 = value_56
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_57 = local_t2p_l1744_8831f91762_0.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = _Cell(value_57)
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = local_t2p_l1749_56fde570e9_6
                                                            value_60 = _Cell(value_59)
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l1753_86c471d44f_35
                                                            value_62 = _Cell(value_61)
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = local_t2p_l1747_13cc937230_3.get()
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be(state, value_58, value_60, value_62, value_64)
                                                            local_t2p_l1749_56fde570e9_6 = value_65
                                        value_30()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_66 = local_t2p_l1750_e488db930d_7
                                value_67 = value_66 + 1.0
                                local_t2p_l1750_e488db930d_7 = value_67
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
                value_68 = local_t2p_l1749_56fde570e9_6
                return value_68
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

_linked_fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1 = False
def fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1(state, local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1"
    global _linked_fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1 = True
    with state._heap.frame(state, (local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1799_9a9d270da1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1801_9eb8df6596_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1800_9f6d11f8b0_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1802_17c11b5b6a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1802_17c11b5b6a_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1802_17c11b5b6a_10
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
                try:
                    value_15 = local_t2p_l1801_9eb8df6596_5
                    value_16 = value_15 - 1.0
                    local_t2p_l1803_f4c2f3757b_16 = value_16
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l1803_f4c2f3757b_16
                            value_19 = value_18 >= 0.0
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l1799_9a9d270da1_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l1803_f4c2f3757b_16
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_22, value_24)
                                    _stmt_stack[-1].append(value_25)
                                    local_t2p_l1804_e97a3c71a2_25 = _roots.bind(_Cell(value_25))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l1802_17c11b5b6a_10
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l1800_9f6d11f8b0_1.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_34 = local_t2p_l1804_e97a3c71a2_25.get()
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = local_t2p_l1803_f4c2f3757b_16
                                            value_37 = value_36
                                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                                            _stmt_stack[-1].append(value_38)
                                            state._heap.poll()
                                            value_39 = _Cell(value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = local_t2p_l1799_9a9d270da1_0.get()
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _roots.keep(_Vector([value_35, value_39, value_41], 3))
                                            local_t2p_l1805_e6b1443515_42 = _roots.bind(_Cell(value_42))
                                        value_44 = _roots.keep(local_t2p_l1805_e6b1443515_42)
                                        value_45 = value_44
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_28, value_33, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l1801_9eb8df6596_5, local_t2p_l1803_f4c2f3757b_16
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l1804_e97a3c71a2_25.get()
                                                _stmt_stack[-1].append(value_51)
                                                _roots.operands[0].append(value_51)
                                                return (value_51,)
                                        _forwarded = value_50()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l1803_f4c2f3757b_16
                                value_53 = value_52 - 1.0
                                local_t2p_l1803_f4c2f3757b_16 = value_53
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782 = False
def fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782(state, local_t2p_l1922_623a4edd21_0, local_t2p_l1923_213ce400fc_1, local_t2p_l1924_9bae484bcf_2, local_t2p_l1925_6dd74d721f_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782"
    global _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782 = True
    with state._heap.frame(state, (local_t2p_l1922_623a4edd21_0, local_t2p_l1923_213ce400fc_1, local_t2p_l1924_9bae484bcf_2, local_t2p_l1925_6dd74d721f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l1922_623a4edd21_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l1926_14e96e0839_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l1924_9bae484bcf_2.get()
                local_t2p_l1927_99582d3672_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1923_213ce400fc_1.get()
                value_12 = local_t2p_l1927_99582d3672_9
                value_13 = value_11 == value_12
                if value_13:
                    try:
                        value_14 = local_t2p_l1927_99582d3672_9
                        value_15 = value_14 + 1.0
                        local_t2p_l1927_99582d3672_9 = value_15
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
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_16 = local_t2p_l1927_99582d3672_9
                            value_17 = local_t2p_l1925_6dd74d721f_3.get()
                            value_18 = value_16 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l1923_213ce400fc_1.get()
                                    local_t2p_l1928_f233828936_20 = value_20
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_22 = local_t2p_l1927_99582d3672_9
                                    local_t2p_l1929_4085aa7148_22 = value_22
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_24 = local_t2p_l1926_14e96e0839_7.get()
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l1927_99582d3672_9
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
                                    local_t2p_l1930_d101fcf8e2_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_31 = local_t2p_l1928_f233828936_20
                                            value_32 = local_t2p_l1929_4085aa7148_22
                                            value_33 = value_31 < value_32
                                            value_34 = value_33
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_34:
                                            break
                                        try:
                                            def value_35():
                                                nonlocal local_t2p_l1927_99582d3672_9, local_t2p_l1928_f233828936_20, local_t2p_l1929_4085aa7148_22
                                                _stmt_stack.append([])
                                                try:
                                                    value_36 = local_t2p_l1928_f233828936_20
                                                    value_37 = local_t2p_l1929_4085aa7148_22
                                                    value_38 = local_t2p_l1928_f233828936_20
                                                    value_39 = value_37 - value_38
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4(state, value_40)
                                                    value_42 = value_36 + value_41
                                                    local_t2p_l1931_a8be34675c_42 = value_42
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_44 = local_t2p_l1922_623a4edd21_0.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l1930_d101fcf8e2_29.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = local_t2p_l1926_14e96e0839_7.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l1931_a8be34675c_42
                                                    value_51 = value_50
                                                    if math.isnan(value_51):
                                                        value_51 = 0
                                                    elif math.isinf(value_51):
                                                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                                    else:
                                                        value_51 = int(value_51)
                                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                                    if value_52 < 0 or value_52 >= len(value_49.cells):
                                                        raise PortableFault(1, None)
                                                    value_53 = value_49.cells[value_52].get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_45, value_47, value_54)
                                                    value_56 = value_55 < 0.0
                                                    if value_56:
                                                        try:
                                                            value_57 = local_t2p_l1931_a8be34675c_42
                                                            local_t2p_l1929_4085aa7148_22 = value_57
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        try:
                                                            value_58 = local_t2p_l1931_a8be34675c_42
                                                            value_59 = value_58 + 1.0
                                                            local_t2p_l1928_f233828936_20 = value_59
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                            value_35()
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
                                with _roots.heap.statement_context:
                                    try:
                                        value_60 = local_t2p_l1927_99582d3672_9
                                        local_t2p_l1932_807f741944_60 = value_60
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_62 = local_t2p_l1932_807f741944_60
                                                value_63 = local_t2p_l1928_f233828936_20
                                                value_64 = value_62 > value_63
                                                value_65 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_65:
                                                break
                                            try:
                                                def value_66():
                                                    nonlocal local_t2p_l1927_99582d3672_9, local_t2p_l1928_f233828936_20, local_t2p_l1929_4085aa7148_22, local_t2p_l1932_807f741944_60
                                                    try:
                                                        value_67 = None
                                                        try:
                                                            value_69 = local_t2p_l1926_14e96e0839_7.get()
                                                            if value_69 is None:
                                                                raise PortableFault(1, None)
                                                            value_70 = value_69.get()
                                                            value_68 = value_70
                                                        except PortableFault as value_71:
                                                            value_67 = value_71
                                                            value_68 = None
                                                        value_72 = local_t2p_l1932_807f741944_60
                                                        value_73 = value_72
                                                        if math.isnan(value_73):
                                                            value_73 = 0
                                                        elif math.isinf(value_73):
                                                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                        else:
                                                            value_73 = int(value_73)
                                                        value_74 = int(value_73) & ((1 << 64) - 1)
                                                        value_75 = local_t2p_l1926_14e96e0839_7.get()
                                                        if value_75 is None:
                                                            raise PortableFault(1, None)
                                                        value_76 = value_75.get()
                                                        value_77 = local_t2p_l1932_807f741944_60
                                                        value_78 = value_77 - 1.0
                                                        value_79 = value_78
                                                        if math.isnan(value_79):
                                                            value_79 = 0
                                                        elif math.isinf(value_79):
                                                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                                        else:
                                                            value_79 = int(value_79)
                                                        value_80 = int(value_79) & ((1 << 64) - 1)
                                                        if value_80 < 0 or value_80 >= len(value_76.cells):
                                                            raise PortableFault(1, None)
                                                        value_81 = value_76.cells[value_80].get()
                                                        if value_67 is not None:
                                                            raise value_67
                                                        if value_74 < 0 or value_74 >= len(value_68.cells):
                                                            raise PortableFault(1, None)
                                                        value_68.cells[value_74].value = value_81
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_66()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_82():
                                                    nonlocal local_t2p_l1927_99582d3672_9, local_t2p_l1928_f233828936_20, local_t2p_l1929_4085aa7148_22, local_t2p_l1932_807f741944_60
                                                    try:
                                                        value_83 = local_t2p_l1932_807f741944_60
                                                        value_84 = value_83 - 1.0
                                                        local_t2p_l1932_807f741944_60 = value_84
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_82()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_85 = None
                                    try:
                                        value_87 = local_t2p_l1926_14e96e0839_7.get()
                                        if value_87 is None:
                                            raise PortableFault(1, None)
                                        value_88 = value_87.get()
                                        value_86 = value_88
                                    except PortableFault as value_89:
                                        value_85 = value_89
                                        value_86 = None
                                    value_90 = local_t2p_l1928_f233828936_20
                                    value_91 = value_90
                                    if math.isnan(value_91):
                                        value_91 = 0
                                    elif math.isinf(value_91):
                                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                    else:
                                        value_91 = int(value_91)
                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                    value_93 = local_t2p_l1930_d101fcf8e2_29.get()
                                    if value_85 is not None:
                                        raise value_85
                                    if value_92 < 0 or value_92 >= len(value_86.cells):
                                        raise PortableFault(1, None)
                                    value_86.cells[value_92].value = value_93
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
                                value_94 = local_t2p_l1927_99582d3672_9
                                value_95 = value_94 + 1.0
                                local_t2p_l1927_99582d3672_9 = value_95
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

_linked_fn_t2p_rt_core_ts_functionApply_233434____9f98effc9d = False
def fn_t2p_rt_core_ts_functionApply_233434____9f98effc9d(state, local_t2p_l2128_b9cd7f34da_0, local_t2p_l2129_037c0c526d_1):
    "Generated function: fn_t2p_rt_core_ts_functionApply_233434____9f98effc9d"
    global _linked_fn_t2p_rt_core_ts_functionApply_233434____9f98effc9d, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_functionApply_233434____9f98effc9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_functionApply_233434____9f98effc9d = True
    with state._heap.frame(state, (local_t2p_l2128_b9cd7f34da_0, local_t2p_l2129_037c0c526d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2129_037c0c526d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2130_58ab0aff0d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2130_58ab0aff0d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2128_b9cd7f34da_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_9)
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2130_58ab0aff0d_6
                        value_13 = value_12.tag
                        value_14 = value_13 == 1
                        value_15 = value_14
                        if not value_14:
                            value_16 = local_t2p_l2130_58ab0aff0d_6
                            value_17 = value_16.tag
                            value_18 = value_17 == 0
                            value_15 = value_18
                        value_19 = value_15
                        if not value_15:
                            value_20 = local_t2p_l2128_b9cd7f34da_0.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = value_20.tag
                            value_22 = value_21 == 7
                            value_19 = value_22
                        if value_19:
                            _stmt_stack.append([])
                            try:
                                value_23 = _Cell("t2p: apply on this noncallable target needs original callsite/object diagnostics")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_23)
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
                        value_25 = local_t2p_l2128_b9cd7f34da_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = value_25.tag
                        value_27 = value_26 == 1
                        if value_27:
                            value_28 = "null"
                        else:
                            value_29 = local_t2p_l2128_b9cd7f34da_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_30)
                            value_32 = value_31 + ""
                            value_33 = "a " + value_32
                            value_28 = value_33
                        local_t2p_l2131_81d0144348_33 = value_28
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2128_b9cd7f34da_0.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_36)
                        value_38 = "Function.prototype.apply was called on " + value_37
                        value_39 = local_t2p_l2131_81d0144348_33
                        value_40 = value_39 + " and not a function"
                        value_41 = ", which is " + value_40
                        value_42 = value_38 + value_41
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_43)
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
                value_45 = local_t2p_l2130_58ab0aff0d_6
                value_46 = value_45.tag
                value_47 = value_46 == 1
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l2130_58ab0aff0d_6
                    value_50 = value_49.tag
                    value_51 = value_50 == 0
                    value_48 = value_51
                if value_48:
                    with _roots.heap.scope_context:
                        try:
                            value_53 = _Vector([], 0)
                            local_t2p_l2132_a3de062bdb_53 = _roots.bind(_Cell(value_53))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l2132_a3de062bdb_53)
                        value_56 = value_55
                    value_52 = value_56
                else:
                    value_57 = local_t2p_l2130_58ab0aff0d_6
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell("apply")
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91(state, value_58, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_52 = value_60
                local_t2p_l2133_a1f614e70a_60 = value_52
                _roots.scopes[-1].append(local_t2p_l2133_a1f614e70a_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l2128_b9cd7f34da_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2129_037c0c526d_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(0.0)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l2133_a1f614e70a_60
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_63, value_68, value_70)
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

_linked_fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4 = False
def fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4(state, local_t2p_l2202_b1dbdc3107_0, local_t2p_l2203_03124d8564_1):
    "Generated function: fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4"
    global _linked_fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectHas_243439____8b6aec82e4 = True
    with state._heap.frame(state, (local_t2p_l2202_b1dbdc3107_0, local_t2p_l2203_03124d8564_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2203_03124d8564_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2204_b1cee2ea92_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2204_b1cee2ea92_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2204_b1cee2ea92_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.has called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                value_13 = local_t2p_l2204_b1cee2ea92_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2203_03124d8564_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_14, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65 = False
def fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_objectHasOwnProperty_3246_834c38c992(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectHasOwnProperty_3246_834c38c992, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectHasOwnProperty_3246_834c38c992), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381 = False
def fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("length")
                _stmt_stack[-1].append(value_3)
                value_4 = 0.0
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3 = False
def fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("call")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("call")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_functionCall_231828____69d020e753(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_functionCall_231828____69d020e753, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_functionCall_231828____69d020e753), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9 = False
def fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(7).value = "AsyncFunction"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96 = False
def fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("shift")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayShift_208356____6af0071166(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayShift_208356____6af0071166, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayShift_208356____6af0071166), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271567____8e848d2bcc = False
def fn_t2p_rt_core_ts_t2p_top_271567____8e848d2bcc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271567____8e848d2bcc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271567____8e848d2bcc, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271567____8e848d2bcc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_271567____8e848d2bcc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("some")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_arraySome_202913____8ea400e55e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_arraySome_202913____8ea400e55e, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_arraySome_202913____8ea400e55e), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272065____f982291de3 = False
def fn_t2p_rt_core_ts_t2p_top_272065____f982291de3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272065____f982291de3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272065____f982291de3, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272065____f982291de3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272065____f982291de3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("splice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arraySplice_209515____48f0456cb4), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda = False
def fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("reduce")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayReduce_212502____c11fc56499(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayReduce_212502____c11fc56499, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayReduce_212502____c11fc56499), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81 = False
def fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81 = True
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
                value_3 = _Cell("replace")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41 = False
def fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41 = True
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
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringToString_172362____7af6470326(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringToString_172362____7af6470326, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringToString_172362____7af6470326), (state, ))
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

_linked_fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674 = False
def fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, local_t2p_l2478_b2fda79303_0):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674"
    global _linked_fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674 = True
    with state._heap.frame(state, (local_t2p_l2478_b2fda79303_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2478_b2fda79303_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e(state, value_3, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_jsSpread_288250____12551b9505 = False
def fn_t2p_rt_core_ts_jsSpread_288250____12551b9505(state, local_t2p_l2520_16dbdfcc6a_0):
    "Generated function: fn_t2p_rt_core_ts_jsSpread_288250____12551b9505"
    global _linked_fn_t2p_rt_core_ts_jsSpread_288250____12551b9505, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSpread_288250____12551b9505:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSpread_288250____12551b9505 = True
    with state._heap.frame(state, (local_t2p_l2520_16dbdfcc6a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2520_16dbdfcc6a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l2521_f60809a409_4 = value_4
                _roots.scopes[-1].append(local_t2p_l2521_f60809a409_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_6 = _Vector([], 0)
                        local_t2p_l2522_df9b567791_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l2522_df9b567791_6)
                    value_9 = value_8
                local_t2p_l2523_477ecb10a0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2523_477ecb10a0_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2521_f60809a409_4
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_12, value_13)
                local_t2p_l2524_9910aa2a64_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_16 = local_t2p_l2524_9910aa2a64_14
                        value_17 = value_16 >= 0.0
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
                            value_19 = local_t2p_l2523_477ecb10a0_9
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l2521_f60809a409_4
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l2524_9910aa2a64_14
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_22, value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = value_20.capacity
                            try:
                                value_20.cells.append(_Cell(value_25))
                                value_27 = len(value_20.cells)
                                value_20.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                                if value_20.capacity != value_26:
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
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l2521_f60809a409_4
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l2524_9910aa2a64_14
                            value_31 = value_30 + 1.0
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_29, value_32)
                            local_t2p_l2524_9910aa2a64_14 = value_33
                        except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l2523_477ecb10a0_9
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

_linked_fn_t2p_rt_core_ts_weakMapDelete_295740____70b179e195 = False
def fn_t2p_rt_core_ts_weakMapDelete_295740____70b179e195(state, local_t2p_l2572_c284b25096_0, local_t2p_l2573_0f832ae1f2_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapDelete_295740____70b179e195"
    global _linked_fn_t2p_rt_core_ts_weakMapDelete_295740____70b179e195, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_weakMapDelete_295740____70b179e195:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_weakMapDelete_295740____70b179e195 = True
    with state._heap.frame(state, (local_t2p_l2572_c284b25096_0, local_t2p_l2573_0f832ae1f2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2572_c284b25096_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2573_0f832ae1f2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284(state, value_4, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21 = False
def fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21"
    global _linked_fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakSetClassCache_289474__38099d3bc5.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakClass_300455____4c04bac0c7(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        state.global_t2p_rt_core_ts_weakSetClassCache_289474__38099d3bc5.value = value_5
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = state.global_t2p_rt_core_ts_weakSetClassCache_289474__38099d3bc5.get()
                _roots.operands[0].append(value_6)
                return value_6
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

_linked_fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2 = False
def fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, local_t2p_l2631_8bbb6d3601_0, local_t2p_l2632_1064e526d8_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2"
    global _linked_fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2 = True
    with state._heap.frame(state, (local_t2p_l2631_8bbb6d3601_0, local_t2p_l2632_1064e526d8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2633_f1f79225a8_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l2633_f1f79225a8_2
                            value_5 = local_t2p_l2631_8bbb6d3601_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l2631_8bbb6d3601_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2633_f1f79225a8_2
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l2631_8bbb6d3601_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l2633_f1f79225a8_2
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l2632_1064e526d8_1.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSameValueZero_137463____970573a0e9(state, value_31, value_33)
                                    value_22 = value_34
                                if value_22:
                                    try:
                                        value_35 = local_t2p_l2633_f1f79225a8_2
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
                                value_36 = local_t2p_l2633_f1f79225a8_2
                                value_37 = value_36 + 1.0
                                local_t2p_l2633_f1f79225a8_2 = value_37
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
                value_38 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_mapConstruct_305733____7522c8a151 = False
def fn_t2p_rt_core_ts_mapConstruct_305733____7522c8a151(state, local_t2p_l2665_801c35dd20_0, local_t2p_l2666_8a1fe421eb_1):
    "Generated function: fn_t2p_rt_core_ts_mapConstruct_305733____7522c8a151"
    global _linked_fn_t2p_rt_core_ts_mapConstruct_305733____7522c8a151, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_mapConstruct_305733____7522c8a151:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_mapConstruct_305733____7522c8a151 = True
    with state._heap.frame(state, (local_t2p_l2665_801c35dd20_0, local_t2p_l2666_8a1fe421eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2665_801c35dd20_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l2665_801c35dd20_0.get()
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
            _stmt_stack.append([])
            try:
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newEntries_302190____71cb642750(state)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2667_ed06f3093e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2667_ed06f3093e_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l2665_801c35dd20_0.get()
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
                value_15 = local_t2p_l2667_ed06f3093e_7
                value_16 = _Cell(value_15)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(17, [value_16])
                if value_9 is not None:
                    raise value_9
                value_10._cell(5).value = _storage._store_1ace6f09ebc9cd(value_10._cell(5).value, value_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2665_801c35dd20_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2666_8a1fe421eb_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562(state, value_19, value_21, value_22)
                _stmt_stack[-1].append(value_23)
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

_linked_fn_t2p_rt_core_ts_mapGet_306198____f223d1f837 = False
def fn_t2p_rt_core_ts_mapGet_306198____f223d1f837(state, local_t2p_l2671_a152dd866f_0, local_t2p_l2672_71cba14d80_1):
    "Generated function: fn_t2p_rt_core_ts_mapGet_306198____f223d1f837"
    global _linked_fn_t2p_rt_core_ts_mapGet_306198____f223d1f837, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapGet_306198____f223d1f837:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapGet_306198____f223d1f837 = True
    with state._heap.frame(state, (local_t2p_l2671_a152dd866f_0, local_t2p_l2672_71cba14d80_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2671_a152dd866f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("get")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2673_d95e56851b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2673_d95e56851b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2673_d95e56851b_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2672_71cba14d80_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_9, value_14)
                local_t2p_l2674_2ea4419074_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2674_2ea4419074_15
                value_18 = value_17 >= 0.0
                if value_18:
                    value_20 = local_t2p_l2673_d95e56851b_6
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l2674_2ea4419074_15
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
                    value_19 = value_27
                else:
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_19 = value_28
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

_linked_fn_t2p_rt_core_ts_mapSize_306988____e71e7a61cb = False
def fn_t2p_rt_core_ts_mapSize_306988____e71e7a61cb(state, local_t2p_l2683_2c4d508d0a_0, local_t2p_l2684_a256f8fb03_1):
    "Generated function: fn_t2p_rt_core_ts_mapSize_306988____e71e7a61cb"
    global _linked_fn_t2p_rt_core_ts_mapSize_306988____e71e7a61cb, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapSize_306988____e71e7a61cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapSize_306988____e71e7a61cb = True
    with state._heap.frame(state, (local_t2p_l2683_2c4d508d0a_0, local_t2p_l2684_a256f8fb03_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2683_2c4d508d0a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("size")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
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

_linked_fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123 = False
def fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123(state, local_t2p_l2769_022f3063b1_0):
    "Generated function: fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123"
    global _linked_fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123 = True
    with state._heap.frame(state, (local_t2p_l2769_022f3063b1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2769_022f3063b1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, value_3, value_4)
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

_linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_c5b21ebb9b = False
def fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_c5b21ebb9b(state, local_t2p_l2850_d0c9530586_0, local_t2p_l2851_bdb525e834_1):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_c5b21ebb9b"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_c5b21ebb9b, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_c5b21ebb9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_c5b21ebb9b = True
    with state._heap.frame(state, (local_t2p_l2850_d0c9530586_0, local_t2p_l2851_bdb525e834_1,)) as _roots:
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
                    try:
                        value_5 = local_t2p_l2850_d0c9530586_0.get()
                        value_6 = _Cell(value_5)
                        value_7 = local_t2p_l2851_bdb525e834_1.get()
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_6, value_8], 2)
                        local_t2p_l2852_530140f03a_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l2852_530140f03a_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_4, value_13)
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

_linked_fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6 = False
def fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6(state, local_t2p_l3010_fc6055190d_0, local_t2p_l3011_99f9ac30b2_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6"
    global _linked_fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6 = True
    with state._heap.frame(state, (local_t2p_l3010_fc6055190d_0, local_t2p_l3011_99f9ac30b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3011_99f9ac30b2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab(state, value_7, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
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

_linked_fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2 = False
def fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2(state, local_t2p_l3022_f46c52d41d_0, local_t2p_l3023_338e3cc57d_1):
    "Generated function: fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2"
    global _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__c4b339aeb2 = True
    with state._heap.frame(state, (local_t2p_l3022_f46c52d41d_0, local_t2p_l3023_338e3cc57d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3023_338e3cc57d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3024_1beeabeac6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3024_1beeabeac6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3024_1beeabeac6_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.preventExtensions called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                value_13 = local_t2p_l3024_1beeabeac6_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6(state, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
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

_linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0 = False
def fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0(state, local_t2p_l3110_03467bd73a_0, local_t2p_l3111_24f8cf993e_1, local_t2p_l3112_0f9e52150b_2, local_t2p_l3113_ef9a7a62f9_3, local_t2p_l3114_2b5dd8e47c_4) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0"
    global _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0 = True
    with state._heap.frame(state, (local_t2p_l3110_03467bd73a_0, local_t2p_l3111_24f8cf993e_1, local_t2p_l3112_0f9e52150b_2, local_t2p_l3113_ef9a7a62f9_3, local_t2p_l3114_2b5dd8e47c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3110_03467bd73a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3111_24f8cf993e_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3115_b7f9135b16_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3115_b7f9135b16_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3115_b7f9135b16_12
                value_15 = value_14.tag
                value_16 = value_15 == 8
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: ++/-- of a BigInt property through this update form is not translated yet")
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3115_b7f9135b16_12
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_20)
                local_t2p_l3116_c5b73a65bf_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = local_t2p_l3116_c5b73a65bf_21
                value_24 = local_t2p_l3112_0f9e52150b_2.get()
                value_25 = value_23 + value_24
                local_t2p_l3117_5fc5e3bfd6_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l3110_03467bd73a_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3111_24f8cf993e_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3117_5fc5e3bfd6_25
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3114_2b5dd8e47c_4.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_28, value_30, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l3113_ef9a7a62f9_3.get()
                if value_38:
                    value_40 = local_t2p_l3116_c5b73a65bf_21
                    value_39 = value_40
                else:
                    value_41 = local_t2p_l3117_5fc5e3bfd6_25
                    value_39 = value_41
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

def fn_t2p_rt_core_ts_jsToPropertyKey_356164____e34654983f(state, local_t2p_l3118_3b84a237d3_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToPropertyKey_356164____e34654983f"
    with state._heap.frame(state, (local_t2p_l3118_3b84a237d3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3118_3b84a237d3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_3)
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

def fn_t2p_rt_core_ts_digitValue_370390____e83c267063(state, local_t2p_l3222_cfa87a9e7e_0, local_t2p_l3223_9d685d90fa_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_digitValue_370390____e83c267063"
    with state._heap.frame(state, (local_t2p_l3222_cfa87a9e7e_0, local_t2p_l3223_9d685d90fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = -(1.0)
                local_t2p_l3224_f2e56703c3_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3222_cfa87a9e7e_0.get()
                value_6 = value_5 >= 48.0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l3222_cfa87a9e7e_0.get()
                    value_9 = value_8 <= 57.0
                    value_7 = value_9
                if value_7:
                    try:
                        value_10 = local_t2p_l3222_cfa87a9e7e_0.get()
                        value_11 = value_10 - 48.0
                        local_t2p_l3224_f2e56703c3_3 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l3222_cfa87a9e7e_0.get()
                        value_13 = value_12 >= 97.0
                        value_14 = value_13
                        if value_13:
                            value_15 = local_t2p_l3222_cfa87a9e7e_0.get()
                            value_16 = value_15 <= 122.0
                            value_14 = value_16
                        if value_14:
                            try:
                                value_17 = local_t2p_l3222_cfa87a9e7e_0.get()
                                value_18 = value_17 - 97.0
                                value_19 = value_18 + 10.0
                                local_t2p_l3224_f2e56703c3_3 = value_19
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l3222_cfa87a9e7e_0.get()
                                value_21 = value_20 >= 65.0
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l3222_cfa87a9e7e_0.get()
                                    value_24 = value_23 <= 90.0
                                    value_22 = value_24
                                if value_22:
                                    try:
                                        value_25 = local_t2p_l3222_cfa87a9e7e_0.get()
                                        value_26 = value_25 - 65.0
                                        value_27 = value_26 + 10.0
                                        local_t2p_l3224_f2e56703c3_3 = value_27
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l3224_f2e56703c3_3
                value_29 = value_28 >= 0.0
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l3224_f2e56703c3_3
                    value_32 = local_t2p_l3223_9d685d90fa_1.get()
                    value_33 = value_31 < value_32
                    value_30 = value_33
                if value_30:
                    value_35 = local_t2p_l3224_f2e56703c3_3
                    value_34 = value_35
                else:
                    value_36 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69 = False
def fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69(state, local_t2p_l3284_e369f983cb_0, local_t2p_l3285_c56f8236ee_1):
    "Generated function: fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69"
    global _linked_fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69 = True
    with state._heap.frame(state, (local_t2p_l3284_e369f983cb_0, local_t2p_l3285_c56f8236ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3285_c56f8236ee_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_numberArg_375369____bd78505077(state, value_4, value_5)
                local_t2p_l3286_ba44afa505_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3286_ba44afa505_6
                value_9 = value_8 < 0.0
                if value_9:
                    try:
                        value_10 = local_t2p_l3286_ba44afa505_6
                        value_11 = -(value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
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
                value_14 = local_t2p_l3286_ba44afa505_6
                value_15 = value_14 == 0.0
                if value_15:
                    try:
                        value_16 = 0.0
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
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
                value_18 = local_t2p_l3286_ba44afa505_6
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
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

_linked_fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290 = False
def fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290(state, local_t2p_l3427_fa9da9f98b_0, local_t2p_l3428_2a1a751935_1):
    "Generated function: fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290"
    global _linked_fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290 = True
    with state._heap.frame(state, (local_t2p_l3427_fa9da9f98b_0, local_t2p_l3428_2a1a751935_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3428_2a1a751935_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3428_2a1a751935_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785(state, value_9, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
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

def fn_t2p_rt_core_ts_compareUnits_396016____a2bfbbf074(state, local_t2p_l3467_f6af81faf5_0, local_t2p_l3468_40c44088df_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_compareUnits_396016____a2bfbbf074"
    with state._heap.frame(state, (local_t2p_l3467_f6af81faf5_0, local_t2p_l3468_40c44088df_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3467_f6af81faf5_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l3468_40c44088df_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 < value_12
                if value_13:
                    value_15 = local_t2p_l3467_f6af81faf5_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_14 = value_19
                else:
                    value_20 = local_t2p_l3468_40c44088df_1.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_14 = value_24
                local_t2p_l3469_9b2211ab75_24 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3470_fcc3c1e2c8_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l3470_fcc3c1e2c8_25
                            value_28 = local_t2p_l3469_9b2211ab75_24
                            value_29 = value_27 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l3467_f6af81faf5_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l3470_fcc3c1e2c8_25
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
                                value_37 = local_t2p_l3468_40c44088df_1.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l3470_fcc3c1e2c8_25
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                value_43 = value_36 != value_42
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l3467_f6af81faf5_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l3470_fcc3c1e2c8_25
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
                                        value_50 = local_t2p_l3468_40c44088df_1.get()
                                        _stmt_stack[-1].append(value_50)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l3470_fcc3c1e2c8_25
                                        value_53 = value_52
                                        if math.isnan(value_53):
                                            value_53 = 0
                                        elif math.isinf(value_53):
                                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                        else:
                                            value_53 = int(value_53)
                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                        if value_54 < 0 or value_54 >= len(value_51.cells):
                                            raise PortableFault(1, None)
                                        value_55 = value_51.cells[value_54].get()
                                        value_56 = value_49 < value_55
                                        if value_56:
                                            value_58 = -(1.0)
                                            value_57 = value_58
                                        else:
                                            value_57 = 1.0
                                        return value_57
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_59 = local_t2p_l3470_fcc3c1e2c8_25
                                value_60 = value_59 + 1.0
                                local_t2p_l3470_fcc3c1e2c8_25 = value_60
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
                value_61 = local_t2p_l3467_f6af81faf5_0.get()
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = len(value_62.cells)
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_66 = local_t2p_l3468_40c44088df_1.get()
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = len(value_67.cells)
                value_69 = int(value_68) & ((1 << 64) - 1)
                value_70 = float(value_69)
                value_71 = value_65 == value_70
                if value_71:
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
                value_72 = local_t2p_l3467_f6af81faf5_0.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                value_77 = local_t2p_l3468_40c44088df_1.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = float(value_80)
                value_82 = value_76 < value_81
                if value_82:
                    value_84 = -(1.0)
                    value_83 = value_84
                else:
                    value_83 = 1.0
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

_linked_fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec = False
def fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec(state, local_t2p_l3487_0ae059df84_0, local_t2p_l3488_9ce0153910_1):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec"
    global _linked_fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec, unit_3d0c4d3b503e, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec = True
    with state._heap.frame(state, (local_t2p_l3487_0ae059df84_0, local_t2p_l3488_9ce0153910_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3487_0ae059df84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_destructureState_397832___f097802045(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3489_24a0ce6706_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3489_24a0ce6706_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = local_t2p_l3489_24a0ce6706_5
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        value_10 = not (value_9)
                        value_11 = value_10
                        if value_10:
                            value_12 = local_t2p_l3489_24a0ce6706_5
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                            value_15 = local_t2p_l3488_9ce0153910_1.get()
                            value_16 = value_14 < value_15
                            value_11 = value_16
                        value_17 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_17:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l3489_24a0ce6706_5
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l3489_24a0ce6706_5
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_21, value_25)
                            local_t2p_l3490_7f184011bf_26 = value_26
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l3490_7f184011bf_26
                            value_29 = value_28 < 0.0
                            if value_29:
                                try:
                                    value_30 = None
                                    try:
                                        value_32 = local_t2p_l3489_24a0ce6706_5
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_31 = value_33
                                    except PortableFault as value_34:
                                        value_30 = value_34
                                        value_31 = None
                                    if value_30 is not None:
                                        raise value_30
                                    value_31._cell(3).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_35 = None
                                    try:
                                        value_37 = local_t2p_l3489_24a0ce6706_5
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        value_36 = value_38
                                    except PortableFault as value_39:
                                        value_35 = value_39
                                        value_36 = None
                                    value_40 = local_t2p_l3490_7f184011bf_26
                                    value_41 = value_40 + 1.0
                                    if value_35 is not None:
                                        raise value_35
                                    value_36._cell(1).value = value_41
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_42 = None
                                    try:
                                        value_44 = local_t2p_l3489_24a0ce6706_5
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_43 = value_45
                                    except PortableFault as value_46:
                                        value_42 = value_46
                                        value_43 = None
                                    value_47 = local_t2p_l3489_24a0ce6706_5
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
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_51 = _Vector([], 0)
                        local_t2p_l3491_9855b17314_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l3491_9855b17314_51)
                    value_54 = value_53
                local_t2p_l3492_880fc14f88_54 = value_54
                _roots.scopes[-1].append(local_t2p_l3492_880fc14f88_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_56 = local_t2p_l3489_24a0ce6706_5
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                        value_59 = not (value_58)
                        value_60 = value_59
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_60:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l3487_0ae059df84_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l3489_24a0ce6706_5
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_62, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l3493_074340d6d2_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l3493_074340d6d2_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l3489_24a0ce6706_5
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                value_72 = not (value_71)
                                if value_72:
                                    _stmt_stack.append([])
                                    try:
                                        value_73 = local_t2p_l3492_880fc14f88_54
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l3493_074340d6d2_67
                                        value_76 = value_74.capacity
                                        try:
                                            value_74.cells.append(_Cell(value_75))
                                            value_77 = len(value_74.cells)
                                            value_74.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                                            if value_74.capacity != value_76:
                                                value_74.owner = object()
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
                value_78 = local_t2p_l3492_880fc14f88_54
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_79)
                _stmt_stack[-1].append(value_80)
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

_linked_fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f = False
def fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f"
    global _linked_fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.get()
                if value_1:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_4 = state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.get()
                                    value_5 = state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.get()
                                    if value_5 is None:
                                        raise PortableFault(1, None)
                                    value_6 = value_5.get()
                                    value_7 = len(value_6.cells)
                                    value_8 = int(value_7) & ((1 << 64) - 1)
                                    value_9 = float(value_8)
                                    value_10 = value_4 < value_9
                                    value_11 = value_10
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_11:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_12 = state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.get()
                                            if value_12 is None:
                                                raise PortableFault(1, None)
                                            value_13 = value_12.get()
                                            value_14 = state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.get()
                                            value_15 = value_14
                                            if math.isnan(value_15):
                                                value_15 = 0
                                            elif math.isinf(value_15):
                                                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                            else:
                                                value_15 = int(value_15)
                                            value_16 = int(value_15) & ((1 << 64) - 1)
                                            if value_16 < 0 or value_16 >= len(value_13.cells):
                                                raise PortableFault(1, None)
                                            value_17 = value_13.cells[value_16].get()
                                            local_t2p_l3532_2f2c2e7d45_17 = value_17
                                            _roots.scopes[-1].append(local_t2p_l3532_2f2c2e7d45_17)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_19 = None
                                            try:
                                                value_21 = state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.get()
                                                _stmt_stack[-1].append(value_21)
                                                if value_21 is None:
                                                    raise PortableFault(1, None)
                                                value_22 = value_21.get()
                                                _stmt_stack[-1].append(value_22)
                                                value_20 = value_22
                                            except PortableFault as value_23:
                                                value_19 = value_23
                                                value_20 = None
                                            value_24 = state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.get()
                                            value_25 = value_24
                                            if math.isnan(value_25):
                                                value_25 = 0
                                            elif math.isinf(value_25):
                                                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                            else:
                                                value_25 = int(value_25)
                                            value_26 = int(value_25) & ((1 << 64) - 1)
                                            def value_27():
                                                def invoke():
                                                    return unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a(state)
                                                def clone():
                                                    return value_27()
                                                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a), (state, ))
                                            value_28 = _roots.keep(value_27())
                                            if value_19 is not None:
                                                raise value_19
                                            if value_26 < 0 or value_26 >= len(value_20.cells):
                                                raise PortableFault(1, None)
                                            value_20.cells[value_26].value = value_28
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_29 = state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.get()
                                            value_30 = value_29 + 1.0
                                            state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.value = value_30
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_31 = local_t2p_l3532_2f2c2e7d45_17
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.invoke()
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_3:
                        raise
                except BaseException as value_3:
                    value_2 = value_3
                if not isinstance(value_2, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_2):
                            _stmt_stack.append([])
                            try:
                                value_33 = state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.get()
                                value_34 = state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = len(value_35.cells)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                value_38 = float(value_37)
                                value_39 = value_33 == value_38
                                if value_39:
                                    _stmt_stack.append([])
                                    try:
                                        def value_40():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_41 = _Vector([], 0)
                                                    local_t2p_l3533_c798d17733_41 = _roots.bind(_Cell(value_41))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_43 = _roots.keep(local_t2p_l3533_c798d17733_41)
                                                value_44 = value_43
                                            return value_44
                                        value_45 = _roots.keep(value_40())
                                        state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.value = value_45
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.value = 0.0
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
                                state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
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

_linked_fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205 = False
def fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6(state)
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

def fn_t2p_rt_core_ts_t2p_static_fn_82676____b49b4ca513(state, local_t2p_l3559_ac8d23812e_0, local_t2p_l3560_2dabadeb34_1, local_t2p_l3561_a47e64c0b1_2, local_t2p_l3562_9e34bd2753_3, local_t2p_l3563_01dfb641a8_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_82676____b49b4ca513"
    with state._heap.frame(state, (local_t2p_l3559_ac8d23812e_0, local_t2p_l3560_2dabadeb34_1, local_t2p_l3561_a47e64c0b1_2, local_t2p_l3562_9e34bd2753_3, local_t2p_l3563_01dfb641a8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3559_ac8d23812e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3560_2dabadeb34_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3562_9e34bd2753_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3563_01dfb641a8_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_isFiniteCache_15314___ini_2b20ff8d6a = False
def fn_t2p_rt_core_ts_isFiniteCache_15314___ini_2b20ff8d6a(state):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCache_15314___ini_2b20ff8d6a"
    global _linked_fn_t2p_rt_core_ts_isFiniteCache_15314___ini_2b20ff8d6a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isFiniteCache_15314___ini_2b20ff8d6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isFiniteCache_15314___ini_2b20ff8d6a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_bigintGlobalCache_138519__cf72ea9b21 = False
def fn_t2p_rt_core_ts_bigintGlobalCache_138519__cf72ea9b21(state):
    "Generated function: fn_t2p_rt_core_ts_bigintGlobalCache_138519__cf72ea9b21"
    global _linked_fn_t2p_rt_core_ts_bigintGlobalCache_138519__cf72ea9b21, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintGlobalCache_138519__cf72ea9b21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintGlobalCache_138519__cf72ea9b21 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_ignorableRanges_187992____faf6bc25b7(state):
    "Generated function: fn_t2p_rt_core_ts_ignorableRanges_187992____faf6bc25b7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l21_5df930dc86_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l21_5df930dc86_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba = False
def fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade = False
def fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20 = False
def fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_273308____ec20480747(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1 = False
def fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274218____9064164740(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa = False
def fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c = False
def fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b(state)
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
