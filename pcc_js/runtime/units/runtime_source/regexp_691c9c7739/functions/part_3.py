# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c = False
def fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, local_t2p_l14242_56042e47cd_0, local_t2p_l14243_54bc937dc7_1, local_t2p_l14244_1a263e09f2_2):
    "Generated function: fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c"
    global _linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c = True
    with state._heap.frame(state, (local_t2p_l14242_56042e47cd_0, local_t2p_l14243_54bc937dc7_1, local_t2p_l14244_1a263e09f2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l14242_56042e47cd_0.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                        if value_6:
                            value_7 = 17.0
                        else:
                            value_7 = 3.0
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l14243_54bc937dc7_1.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = len(value_10.cells)
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        if 2.0 == 0.0:
                            value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 2.0))
                        else:
                            value_14 = value_13 / 2.0
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l14244_1a263e09f2_2.get()
                        if value_16:
                            value_17 = 1.0
                        else:
                            value_17 = 0.0
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_8, value_15, value_18], 3))
                        local_t2p_l14245_34650b6e2c_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l14245_34650b6e2c_19)
                    value_22 = value_21
                local_t2p_l14246_4bea4fe61a_22 = value_22
                _roots.scopes[-1].append(local_t2p_l14246_4bea4fe61a_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l14246_4bea4fe61a_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l14243_54bc937dc7_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l14246_4bea4fe61a_22
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894 = False
def fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894(state, local_t2p_l14456_9b8c3c6885_0):
    "Generated function: fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894"
    global _linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894 = True
    with state._heap.frame(state, (local_t2p_l14456_9b8c3c6885_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14456_9b8c3c6885_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l14456_9b8c3c6885_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l14457_547a3c58b6_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l14457_547a3c58b6_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l14457_547a3c58b6_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 22
                            if value_13:
                                try:
                                    value_14 = local_t2p_l14457_547a3c58b6_9
                                    if value_14.tag != 22:
                                        raise PortableFault(1, None)
                                    value_15 = value_14._read(0)
                                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                                    _roots.operands[0].append(value_16)
                                    return value_16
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
                value_17 = _Cell("RegExp.prototype.source getter called on non-RegExp object")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17)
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

_linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67 = False
def fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, local_t2p_l14469_f7cd9aae5c_0, local_t2p_l14470_b8e2e173aa_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67"
    global _linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67 = True
    with state._heap.frame(state, (local_t2p_l14469_f7cd9aae5c_0, local_t2p_l14470_b8e2e173aa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l14469_f7cd9aae5c_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333(state, value_5)
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = _roots.keep(value_8(value_7))
                        local_t2p_l14471_0389ded0b5_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l14471_0389ded0b5_9)
                    value_12 = value_11
                local_t2p_l14472_ec913e9bc7_12 = value_12
                _roots.scopes[-1].append(local_t2p_l14472_ec913e9bc7_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l14470_b8e2e173aa_1.get()
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = value_16(value_15)
                        local_t2p_l14473_c805488f96_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l14473_c805488f96_17)
                    value_20 = value_19
                local_t2p_l14474_08fcfcd1aa_20 = value_20
                _roots.scopes[-1].append(local_t2p_l14474_08fcfcd1aa_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14475_96a15a5789_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l14475_96a15a5789_21
                            value_24 = local_t2p_l14472_ec913e9bc7_12
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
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
                                value_31 = local_t2p_l14472_ec913e9bc7_12
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l14475_96a15a5789_21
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
                                value_37 = local_t2p_l14474_08fcfcd1aa_20
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = 0.0
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_38.cells[value_40].get()
                                value_42 = value_36 == value_41
                                if value_42:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l14475_96a15a5789_21
                                value_44 = value_43 + 1.0
                                local_t2p_l14475_96a15a5789_21 = value_44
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

_linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67 = False
def fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67(state, local_t2p_l14497_360dc457e0_0, local_t2p_l14498_441dacac58_1):
    "Generated function: fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67"
    global _linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67 = True
    with state._heap.frame(state, (local_t2p_l14497_360dc457e0_0, local_t2p_l14498_441dacac58_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14497_360dc457e0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("exec")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l14499_c3a4782153_7 = value_7
                _roots.scopes[-1].append(local_t2p_l14499_c3a4782153_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l14497_360dc457e0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("g")
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, value_11, value_12)
                local_t2p_l14500_74fda3e778_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l14497_360dc457e0_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("y")
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, value_17, value_18)
                local_t2p_l14501_3b6fbcc732_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l14497_360dc457e0_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_26)
                local_t2p_l14502_efcbe742e1_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l14500_74fda3e778_13
                value_30 = not (value_29)
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l14501_3b6fbcc732_19
                    value_33 = not (value_32)
                    value_31 = value_33
                if value_31:
                    try:
                        local_t2p_l14502_efcbe742e1_27 = 0.0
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
                value_34 = local_t2p_l14499_c3a4782153_7
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l14502_efcbe742e1_27
                    value_39 = value_38 > 0.0
                    value_37 = value_39
                value_40 = value_37
                if value_37:
                    value_41 = local_t2p_l14502_efcbe742e1_27
                    value_42 = local_t2p_l14498_441dacac58_1.get()
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = len(value_43.cells)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = value_41 < value_46
                    value_40 = value_47
                value_48 = value_40
                if value_40:
                    value_49 = local_t2p_l14498_441dacac58_1.get()
                    _stmt_stack[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l14502_efcbe742e1_27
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
                    value_55 = value_54 >= 56320.0
                    value_48 = value_55
                value_56 = value_48
                if value_48:
                    value_57 = local_t2p_l14498_441dacac58_1.get()
                    _stmt_stack[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l14502_efcbe742e1_27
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
                    value_63 = value_62 <= 57343.0
                    value_56 = value_63
                value_64 = value_56
                if value_56:
                    value_65 = local_t2p_l14498_441dacac58_1.get()
                    _stmt_stack[-1].append(value_65)
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l14502_efcbe742e1_27
                    value_68 = value_67 - 1.0
                    value_69 = value_68
                    if math.isnan(value_69):
                        value_69 = 0
                    elif math.isinf(value_69):
                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                    else:
                        value_69 = int(value_69)
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    if value_70 < 0 or value_70 >= len(value_66.cells):
                        raise PortableFault(1, None)
                    value_71 = value_66.cells[value_70].get()
                    value_72 = value_71 >= 55296.0
                    value_64 = value_72
                value_73 = value_64
                if value_64:
                    value_74 = local_t2p_l14498_441dacac58_1.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l14502_efcbe742e1_27
                    value_77 = value_76 - 1.0
                    value_78 = value_77
                    if math.isnan(value_78):
                        value_78 = 0
                    elif math.isinf(value_78):
                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                    else:
                        value_78 = int(value_78)
                    value_79 = int(value_78) & ((1 << 64) - 1)
                    if value_79 < 0 or value_79 >= len(value_75.cells):
                        raise PortableFault(1, None)
                    value_80 = value_75.cells[value_79].get()
                    value_81 = value_80 <= 56319.0
                    value_73 = value_81
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l14501_3b6fbcc732_19
                        value_83 = not (value_82)
                        if value_83:
                            _stmt_stack.append([])
                            try:
                                value_84 = _Cell("t2p: Unicode global lastIndex inside a surrogate pair needs the native search-start profile")
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_84)
                                _stmt_stack[-1].append(value_85)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_86 = _Vector([], 0)
                                        local_t2p_l14503_3b1e3d93a4_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = _roots.keep(local_t2p_l14503_3b1e3d93a4_86)
                                    value_89 = value_88
                                _roots.operands[0].append(value_89)
                                return value_89
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_90 = local_t2p_l14502_efcbe742e1_27
                        value_91 = value_90 - 1.0
                        local_t2p_l14502_efcbe742e1_27 = value_91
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
                        value_92 = _Vector([], 0)
                        local_t2p_l14504_45c7fa70da_92 = _roots.bind(_Cell(value_92))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = _roots.keep(local_t2p_l14504_45c7fa70da_92)
                    value_95 = value_94
                local_t2p_l14505_d9a1fdab33_95 = _roots.bind(_Cell(value_95))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    while True:
                        try:
                            value_97 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_97:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l14502_efcbe742e1_27
                                value_99 = local_t2p_l14498_441dacac58_1.get()
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = len(value_100.cells)
                                value_102 = int(value_101) & ((1 << 64) - 1)
                                value_103 = float(value_102)
                                value_104 = value_98 > value_103
                                if value_104:
                                    with _roots.heap.statement_context:
                                        value_105 = local_t2p_l14500_74fda3e778_13
                                        value_106 = value_105
                                        if not value_105:
                                            value_107 = local_t2p_l14501_3b6fbcc732_19
                                            value_106 = value_107
                                        if value_106:
                                            def value_108():
                                                nonlocal local_t2p_l14500_74fda3e778_13, local_t2p_l14501_3b6fbcc732_19, local_t2p_l14502_efcbe742e1_27
                                                with _roots.heap.statement_context:
                                                    value_109 = local_t2p_l14497_360dc457e0_0.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _storage._copy_722c8d56560652(value_109, False)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = _Cell("lastIndex")
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = 0.0
                                                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_113,))
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_111, value_112, value_115)
                                            value_108()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_117():
                                            nonlocal local_t2p_l14500_74fda3e778_13, local_t2p_l14501_3b6fbcc732_19, local_t2p_l14502_efcbe742e1_27
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_118 = _Vector([], 0)
                                                    local_t2p_l14506_9ac8753b3b_118 = _roots.bind(_Cell(value_118))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_120 = _roots.keep(local_t2p_l14506_9ac8753b3b_118)
                                                value_121 = value_120
                                            return value_121
                                        value_122 = _roots.keep(value_117())
                                        _roots.operands[0].append(value_122)
                                        return value_122
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_123 = local_t2p_l14499_c3a4782153_7
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l14498_441dacac58_1.get()
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l14502_efcbe742e1_27
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1(state, value_124, value_126, value_128)
                                _stmt_stack[-1].append(value_129)
                                local_t2p_l14505_d9a1fdab33_95.value = value_129
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l14505_d9a1fdab33_95.get()
                                _stmt_stack[-1].append(value_130)
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = len(value_131.cells)
                                value_133 = int(value_132) & ((1 << 64) - 1)
                                value_134 = float(value_133)
                                value_135 = value_134 > 0.0
                                if value_135:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_136 = local_t2p_l14501_3b6fbcc732_19
                                if value_136:
                                    with _roots.heap.statement_context:
                                        value_137 = local_t2p_l14497_360dc457e0_0.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _storage._copy_722c8d56560652(value_137, False)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _Cell("lastIndex")
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = 0.0
                                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_141,))
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_139, value_140, value_143)
                                    with _roots.heap.statement_context:
                                        def value_145():
                                            nonlocal local_t2p_l14500_74fda3e778_13, local_t2p_l14501_3b6fbcc732_19, local_t2p_l14502_efcbe742e1_27
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_146 = _Vector([], 0)
                                                    local_t2p_l14507_4d7e6f7069_146 = _roots.bind(_Cell(value_146))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_148 = _roots.keep(local_t2p_l14507_4d7e6f7069_146)
                                                value_149 = value_148
                                            return value_149
                                        value_150 = _roots.keep(value_145())
                                        _roots.operands[0].append(value_150)
                                        return value_150
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_151 = local_t2p_l14502_efcbe742e1_27
                                value_152 = local_t2p_l14502_efcbe742e1_27
                                value_153 = local_t2p_l14498_441dacac58_1.get()
                                _stmt_stack[-1].append(value_153)
                                if value_153 is None:
                                    raise PortableFault(1, None)
                                value_154 = value_153.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = len(value_154.cells)
                                value_156 = int(value_155) & ((1 << 64) - 1)
                                value_157 = float(value_156)
                                value_158 = value_152 < value_157
                                value_159 = value_158
                                if value_158:
                                    value_160 = local_t2p_l14499_c3a4782153_7
                                    if value_160 is None:
                                        raise PortableFault(1, None)
                                    value_161 = value_160.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = (value_161._fields[4].get() if value_161._addressed & (1 << 4) else value_161._fields[4])
                                    value_159 = value_162
                                if value_159:
                                    value_164 = local_t2p_l14498_441dacac58_1.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l14502_efcbe742e1_27
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(True)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_165, value_167, value_168)
                                    value_163 = value_169
                                else:
                                    value_163 = 1.0
                                value_170 = value_151 + value_163
                                local_t2p_l14502_efcbe742e1_27 = value_170
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l14500_74fda3e778_13
                value_172 = value_171
                if not value_171:
                    value_173 = local_t2p_l14501_3b6fbcc732_19
                    value_172 = value_173
                if value_172:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l14497_360dc457e0_0.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _storage._copy_722c8d56560652(value_174, False)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l14505_d9a1fdab33_95.get()
                        _stmt_stack[-1].append(value_178)
                        if value_178 is None:
                            raise PortableFault(1, None)
                        value_179 = value_178.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = 1.0
                        if math.isnan(value_180):
                            value_180 = 0
                        elif math.isinf(value_180):
                            value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                        else:
                            value_180 = int(value_180)
                        value_181 = int(value_180) & ((1 << 64) - 1)
                        if value_181 < 0 or value_181 >= len(value_179.cells):
                            raise PortableFault(1, None)
                        value_182 = value_179.cells[value_181].get()
                        value_183 = value_182
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_183,))
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_176, value_177, value_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_187 = local_t2p_l14505_d9a1fdab33_95.get()
                _roots.operands[0].append(value_187)
                return value_187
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933 = False
def fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933(state, local_t2p_l14653_66220449dd_0, local_t2p_l14654_c24074a73f_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933, unit_4d89f1d7a209, unit_51fda80c043a, unit_5229676a188f, unit_73e301235121, unit_74a9ef478e7d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933 = True
    with state._heap.frame(state, (local_t2p_l14653_66220449dd_0, local_t2p_l14654_c24074a73f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14654_c24074a73f_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l14654_c24074a73f_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = 0.0
                    if math.isnan(value_12):
                        value_12 = 0
                    elif math.isinf(value_12):
                        value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                    else:
                        value_12 = int(value_12)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    if value_13 < 0 or value_13 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17)
                local_t2p_l14655_1df63416b4_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l14653_66220449dd_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22(state, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l14656_4dd403075f_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14656_4dd403075f_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l14653_66220449dd_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("flags")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_30)
                local_t2p_l14657_7649b2355d_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l14657_7649b2355d_31
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(117.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_34, value_35)
                value_37 = value_36
                if not value_36:
                    value_38 = local_t2p_l14657_7649b2355d_31
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(118.0)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_39, value_40)
                    value_37 = value_41
                local_t2p_l14658_84752c982d_41 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l14656_4dd403075f_23
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l14653_66220449dd_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l14657_7649b2355d_31
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(121.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_50, value_51)
                        if value_52:
                            value_54 = local_t2p_l14657_7649b2355d_31
                            value_53 = value_54
                        else:
                            value_55 = local_t2p_l14657_7649b2355d_31
                            value_56 = value_55 + "y"
                            value_53 = value_56
                        value_57 = value_53
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _roots.keep(_Vector([value_48, value_59], 2))
                        local_t2p_l14659_23ea1a9d1b_60 = _roots.bind(_Cell(value_60))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l14659_23ea1a9d1b_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_45, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l14660_0dd34d95a7_65 = value_65
                _roots.scopes[-1].append(local_t2p_l14660_0dd34d95a7_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l14654_c24074a73f_1.get()
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = len(value_68.cells)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = float(value_70)
                value_72 = value_71 > 1.0
                if value_72:
                    value_74 = local_t2p_l14654_c24074a73f_1.get()
                    _stmt_stack[-1].append(value_74)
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
                    _stmt_stack[-1].append(value_78)
                    value_79 = _storage._copy_722c8d56560652(value_78, False)
                    _stmt_stack[-1].append(value_79)
                    value_73 = value_79
                else:
                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_80)
                    value_73 = value_80
                local_t2p_l14661_d0e332b02d_80 = value_73
                _roots.scopes[-1].append(local_t2p_l14661_d0e332b02d_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l14661_d0e332b02d_80
                value_83 = _storage._read_tag_722c8d56560652(value_82, _roots.operands[-1])
                value_84 = value_83 == 0
                if value_84:
                    value_85 = 4294967295.0
                else:
                    value_86 = local_t2p_l14661_d0e332b02d_80
                    value_87 = _storage._copy_722c8d56560652(value_86, False)
                    _stmt_stack[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_88)
                    value_85 = value_89
                local_t2p_l14662_d0a3dea818_89 = value_85
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_91 = local_t2p_l14655_1df63416b4_18
                        value_92 = value_91.encode('utf-16-le')
                        def value_93(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_94 = value_93(value_92)
                        local_t2p_l14663_90da244316_94 = _roots.bind(_Cell(value_94))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l14663_90da244316_94)
                    value_97 = value_96
                local_t2p_l14664_42dcdd088d_97 = value_97
                _roots.scopes[-1].append(local_t2p_l14664_42dcdd088d_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_99 = _Vector([], 0)
                        local_t2p_l14665_5bfad650e7_99 = _roots.bind(_Cell(value_99))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_101 = _roots.keep(local_t2p_l14665_5bfad650e7_99)
                    value_102 = value_101
                local_t2p_l14666_bf4c6f8550_102 = _roots.bind(_Cell(value_102))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l14662_d0a3dea818_89
                value_105 = value_104 == 0.0
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l14666_bf4c6f8550_102.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        _roots.operands[0].append(value_108)
                        return value_108
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_109 = local_t2p_l14664_42dcdd088d_97
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = len(value_110.cells)
                value_112 = int(value_111) & ((1 << 64) - 1)
                value_113 = float(value_112)
                value_114 = value_113 == 0.0
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l14660_0dd34d95a7_65
                        value_116 = _storage._copy_722c8d56560652(value_115, False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l14655_1df63416b4_18
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_117, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = value_120.tag
                        value_122 = value_121 == 1
                        if value_122:
                            _stmt_stack.append([])
                            try:
                                value_123 = local_t2p_l14666_bf4c6f8550_102.get()
                                _stmt_stack[-1].append(value_123)
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l14655_1df63416b4_18
                                value_126 = value_125
                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                                _stmt_stack[-1].append(value_127)
                                value_128 = value_124.capacity
                                try:
                                    value_124.cells.append(_Cell(value_127))
                                    value_129 = len(value_124.cells)
                                    value_124.capacity = value_128 if value_129 <= value_128 else max(value_129, max(1, value_128 * 2))
                                    if value_124.capacity != value_128:
                                        value_124.owner = object()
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
                        value_130 = local_t2p_l14666_bf4c6f8550_102.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_131)
                        _stmt_stack[-1].append(value_132)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14667_7e3261d523_132 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14668_e3b014f92b_133 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_135 = local_t2p_l14668_e3b014f92b_133
                        value_136 = local_t2p_l14664_42dcdd088d_97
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l14660_0dd34d95a7_65
                                value_144 = _storage._copy_722c8d56560652(value_143, False)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("lastIndex")
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l14668_e3b014f92b_133
                                value_148 = value_147
                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_148,))
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_145, value_146, value_150)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_152 = local_t2p_l14660_0dd34d95a7_65
                                value_153 = _storage._copy_722c8d56560652(value_152, False)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = local_t2p_l14655_1df63416b4_18
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_154, value_156)
                                _stmt_stack[-1].append(value_157)
                                local_t2p_l14669_96a24da7db_157 = _roots.bind(_Cell(value_157))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l14669_96a24da7db_157.get()
                                _stmt_stack[-1].append(value_159)
                                value_160 = _storage._read_tag_722c8d56560652(value_159, _roots.operands[-1])
                                value_161 = value_160 == 1
                                if value_161:
                                    _stmt_stack.append([])
                                    try:
                                        value_162 = local_t2p_l14664_42dcdd088d_97
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = local_t2p_l14668_e3b014f92b_133
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l14658_84752c982d_41
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_163, value_165, value_167)
                                        local_t2p_l14668_e3b014f92b_133 = value_168
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_169 = local_t2p_l14660_0dd34d95a7_65
                                value_170 = _storage._copy_722c8d56560652(value_169, False)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("lastIndex")
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_174)
                                local_t2p_l14670_20fa6506b2_175 = value_175
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l14670_20fa6506b2_175
                                value_178 = local_t2p_l14664_42dcdd088d_97
                                if value_178 is None:
                                    raise PortableFault(1, None)
                                value_179 = value_178.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = len(value_179.cells)
                                value_181 = int(value_180) & ((1 << 64) - 1)
                                value_182 = float(value_181)
                                value_183 = value_177 > value_182
                                if value_183:
                                    try:
                                        value_184 = local_t2p_l14664_42dcdd088d_97
                                        if value_184 is None:
                                            raise PortableFault(1, None)
                                        value_185 = value_184.get()
                                        value_186 = len(value_185.cells)
                                        value_187 = int(value_186) & ((1 << 64) - 1)
                                        value_188 = float(value_187)
                                        local_t2p_l14670_20fa6506b2_175 = value_188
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
                                value_189 = local_t2p_l14670_20fa6506b2_175
                                value_190 = local_t2p_l14667_7e3261d523_132
                                value_191 = value_189 == value_190
                                if value_191:
                                    _stmt_stack.append([])
                                    try:
                                        value_192 = local_t2p_l14664_42dcdd088d_97
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = local_t2p_l14668_e3b014f92b_133
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = local_t2p_l14658_84752c982d_41
                                        value_197 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_193, value_195, value_197)
                                        local_t2p_l14668_e3b014f92b_133 = value_198
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_199 = local_t2p_l14666_bf4c6f8550_102.get()
                                _stmt_stack[-1].append(value_199)
                                if value_199 is None:
                                    raise PortableFault(1, None)
                                value_200 = value_199.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = local_t2p_l14664_42dcdd088d_97
                                if value_201 is None:
                                    raise PortableFault(1, None)
                                value_202 = value_201.get()
                                _stmt_stack[-1].append(value_202)
                                value_203 = local_t2p_l14667_7e3261d523_132
                                value_204 = value_203
                                if math.isnan(value_204):
                                    value_204 = 0
                                elif math.isinf(value_204):
                                    value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                else:
                                    value_204 = int(value_204)
                                value_205 = int(value_204) & ((1 << 64) - 1)
                                value_206 = local_t2p_l14668_e3b014f92b_133
                                value_207 = value_206
                                if math.isnan(value_207):
                                    value_207 = 0
                                elif math.isinf(value_207):
                                    value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                else:
                                    value_207 = int(value_207)
                                value_208 = int(value_207) & ((1 << 64) - 1)
                                if value_205 < 0 or value_208 < value_205 or value_208 > len(value_202.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_209 = _roots.keep(bytearray())
                                for value_210 in range(value_205, value_208):
                                    value_211 = _roots.keep(value_202.cells[value_210].get())
                                    if not (0 <= value_211 <= 65535) or int(value_211) != value_211:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_212 = int(value_211)
                                    value_209.append(value_212 & 255)
                                    value_209.append(value_212 >> 8)
                                try:
                                    value_213 = value_209.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_214 = value_213
                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                _stmt_stack[-1].append(value_215)
                                value_216 = value_200.capacity
                                try:
                                    value_200.cells.append(_Cell(value_215))
                                    value_217 = len(value_200.cells)
                                    value_200.capacity = value_216 if value_217 <= value_216 else max(value_217, max(1, value_216 * 2))
                                    if value_200.capacity != value_216:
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
                            _stmt_stack.append([])
                            try:
                                value_218 = local_t2p_l14666_bf4c6f8550_102.get()
                                _stmt_stack[-1].append(value_218)
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _stmt_stack[-1].append(value_219)
                                value_220 = len(value_219.cells)
                                value_221 = int(value_220) & ((1 << 64) - 1)
                                value_222 = float(value_221)
                                value_223 = local_t2p_l14662_d0a3dea818_89
                                value_224 = value_222 == value_223
                                if value_224:
                                    _stmt_stack.append([])
                                    try:
                                        value_225 = local_t2p_l14666_bf4c6f8550_102.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_226)
                                        _stmt_stack[-1].append(value_227)
                                        _roots.operands[0].append(value_227)
                                        return value_227
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                value_228 = local_t2p_l14670_20fa6506b2_175
                                local_t2p_l14667_7e3261d523_132 = value_228
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l14669_96a24da7db_157.get()
                                _stmt_stack[-1].append(value_229)
                                value_230 = _storage._copy_722c8d56560652(value_229, False)
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell("length")
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_231, value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_234)
                                local_t2p_l14671_ece732d261_235 = value_235
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l14672_d2800b83a9_236 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_238 = local_t2p_l14672_d2800b83a9_236
                                            value_239 = local_t2p_l14671_ece732d261_235
                                            value_240 = value_238 < value_239
                                            value_241 = value_240
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_241:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l14655_1df63416b4_18, local_t2p_l14657_7649b2355d_31, local_t2p_l14658_84752c982d_41, local_t2p_l14662_d0a3dea818_89, local_t2p_l14667_7e3261d523_132, local_t2p_l14668_e3b014f92b_133, local_t2p_l14670_20fa6506b2_175, local_t2p_l14671_ece732d261_235, local_t2p_l14672_d2800b83a9_236
                                                with _roots.heap.statement_context:
                                                    value_243 = local_t2p_l14666_bf4c6f8550_102.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    if value_243 is None:
                                                        raise PortableFault(1, None)
                                                    value_244 = value_243.get()
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l14669_96a24da7db_157.get()
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _storage._copy_722c8d56560652(value_245, False)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_248 = local_t2p_l14672_d2800b83a9_236
                                                            local_t2p_l14673_c14a07896a_248 = value_248
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_250 = local_t2p_l14673_c14a07896a_248
                                                        value_251 = value_250 == 0.0
                                                        if value_251:
                                                            value_252 = "0"
                                                        else:
                                                            value_253 = local_t2p_l14673_c14a07896a_248
                                                            value_254 = _roots.keep(_t2p_float_text(value_253, 64, "Decimal"))
                                                            value_252 = value_254
                                                        value_255 = _roots.keep(value_252)
                                                    value_256 = value_255 + ""
                                                    value_257 = "" + value_256
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_247, value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = value_244.capacity
                                                    try:
                                                        value_244.cells.append(_Cell(value_259))
                                                        value_261 = len(value_244.cells)
                                                        value_244.capacity = value_260 if value_261 <= value_260 else max(value_261, max(1, value_260 * 2))
                                                        if value_244.capacity != value_260:
                                                            value_244.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_262 = local_t2p_l14666_bf4c6f8550_102.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    if value_262 is None:
                                                        raise PortableFault(1, None)
                                                    value_263 = value_262.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = len(value_263.cells)
                                                    value_265 = int(value_264) & ((1 << 64) - 1)
                                                    value_266 = float(value_265)
                                                    value_267 = local_t2p_l14662_d0a3dea818_89
                                                    value_268 = value_266 == value_267
                                                    if value_268:
                                                        with _roots.heap.statement_context:
                                                            value_269 = local_t2p_l14666_bf4c6f8550_102.get()
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = _Cell(value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            value_271 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_270)
                                                            _stmt_stack[-1].append(value_271)
                                                            _roots.operands[0].append(value_271)
                                                            return (value_271,)
                                                    else:
                                                        pass
                                            _forwarded = value_242()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_272():
                                                nonlocal local_t2p_l14655_1df63416b4_18, local_t2p_l14657_7649b2355d_31, local_t2p_l14658_84752c982d_41, local_t2p_l14662_d0a3dea818_89, local_t2p_l14667_7e3261d523_132, local_t2p_l14668_e3b014f92b_133, local_t2p_l14670_20fa6506b2_175, local_t2p_l14671_ece732d261_235, local_t2p_l14672_d2800b83a9_236
                                                try:
                                                    value_273 = local_t2p_l14672_d2800b83a9_236
                                                    value_274 = value_273 + 1.0
                                                    local_t2p_l14672_d2800b83a9_236 = value_274
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_272()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_275 = local_t2p_l14667_7e3261d523_132
                                local_t2p_l14668_e3b014f92b_133 = value_275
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
                value_276 = local_t2p_l14666_bf4c6f8550_102.get()
                _stmt_stack[-1].append(value_276)
                if value_276 is None:
                    raise PortableFault(1, None)
                value_277 = value_276.get()
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l14664_42dcdd088d_97
                if value_278 is None:
                    raise PortableFault(1, None)
                value_279 = value_278.get()
                _stmt_stack[-1].append(value_279)
                value_280 = local_t2p_l14667_7e3261d523_132
                value_281 = value_280
                if math.isnan(value_281):
                    value_281 = 0
                elif math.isinf(value_281):
                    value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                else:
                    value_281 = int(value_281)
                value_282 = int(value_281) & ((1 << 64) - 1)
                value_283 = local_t2p_l14664_42dcdd088d_97
                if value_283 is None:
                    raise PortableFault(1, None)
                value_284 = value_283.get()
                _stmt_stack[-1].append(value_284)
                value_285 = len(value_284.cells)
                value_286 = int(value_285) & ((1 << 64) - 1)
                value_287 = float(value_286)
                value_288 = value_287
                if math.isnan(value_288):
                    value_288 = 0
                elif math.isinf(value_288):
                    value_288 = ((1 << 64) - 1) if value_288 > 0 else 0
                else:
                    value_288 = int(value_288)
                value_289 = int(value_288) & ((1 << 64) - 1)
                if value_282 < 0 or value_289 < value_282 or value_289 > len(value_279.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_290 = _roots.keep(bytearray())
                for value_291 in range(value_282, value_289):
                    value_292 = _roots.keep(value_279.cells[value_291].get())
                    if not (0 <= value_292 <= 65535) or int(value_292) != value_292:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_293 = int(value_292)
                    value_290.append(value_293 & 255)
                    value_290.append(value_293 >> 8)
                try:
                    value_294 = value_290.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_295 = value_294
                value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                _stmt_stack[-1].append(value_296)
                value_297 = value_277.capacity
                try:
                    value_277.cells.append(_Cell(value_296))
                    value_298 = len(value_277.cells)
                    value_277.capacity = value_297 if value_298 <= value_297 else max(value_298, max(1, value_297 * 2))
                    if value_277.capacity != value_297:
                        value_277.owner = object()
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
                value_299 = local_t2p_l14666_bf4c6f8550_102.get()
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_300)
                _stmt_stack[-1].append(value_301)
                _roots.operands[0].append(value_301)
                return value_301
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2 = False
def fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("source")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get source")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d, invoke, clone, state._function_code(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62 = False
def fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("dotAll")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get dotAll")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("s")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada = False
def fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d8e5d33add = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d8e5d33add(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d8e5d33add"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d8e5d33add, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d8e5d33add:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d8e5d33add = True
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5e091c3279 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5e091c3279(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5e091c3279"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5e091c3279, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5e091c3279:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5e091c3279 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f787af364c = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f787af364c(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f787af364c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f787af364c, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f787af364c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f787af364c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5(state)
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
