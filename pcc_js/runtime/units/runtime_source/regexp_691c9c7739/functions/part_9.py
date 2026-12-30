# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38 = False
def fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, local_t2p_l14053_6b406f8340_0, local_t2p_l14054_3137f38446_1):
    "Generated function: fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38"
    global _linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38 = True
    with state._heap.frame(state, (local_t2p_l14053_6b406f8340_0, local_t2p_l14054_3137f38446_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14053_6b406f8340_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 4
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l14053_6b406f8340_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 4:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        value_14 = value_13 + "/"
                        value_15 = "Invalid regular expression: /" + value_14
                        value_16 = local_t2p_l14053_6b406f8340_0.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[11].get() if value_17._addressed & (1 << 11) else value_17._fields[11])
                        value_19 = value_18 + ": "
                        value_20 = local_t2p_l14054_3137f38446_1.get()
                        value_21 = value_20 + ""
                        value_22 = value_19 + value_21
                        value_23 = value_15 + value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_9, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_26)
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
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l14055_c8f56dbb48_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l14055_c8f56dbb48_28)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = "Invalid regular expression: /"
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                _stmt_stack[-1].append(value_33)
                state._heap.poll()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14053_6b406f8340_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[10].get() if value_36._addressed & (1 << 10) else value_36._fields[10])
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l14056_f385305026_40 = value_40
                _roots.scopes[-1].append(local_t2p_l14056_f385305026_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l14056_f385305026_40
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14053_6b406f8340_0.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = (value_46._fields[11].get() if value_46._addressed & (1 << 11) else value_46._fields[11])
                value_48 = "/" + value_47
                value_49 = local_t2p_l14054_3137f38446_1.get()
                value_50 = value_49 + ""
                value_51 = ": " + value_50
                value_52 = value_48 + value_51
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                _stmt_stack[-1].append(value_54)
                state._heap.poll()
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_44, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l14057_ee9ace8852_56 = value_56
                _roots.scopes[-1].append(local_t2p_l14057_ee9ace8852_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l14058_cf7fe3e09c_61 = value_61
                _roots.scopes[-1].append(local_t2p_l14058_cf7fe3e09c_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l14058_cf7fe3e09c_61
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("message")
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l14057_ee9ace8852_56
                value_68 = _storage._copy_722c8d56560652(value_67, False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_65, value_66, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l14058_cf7fe3e09c_61
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_73)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_75 = _Vector([], 0)
                        local_t2p_l14059_25788c53af_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l14059_25788c53af_75)
                    value_78 = value_77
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

_linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052 = False
def fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052(state, local_t2p_l14072_271744af41_0, local_t2p_l14073_c266697456_1, local_t2p_l14074_1c454c851a_2) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052"
    global _linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052, unit_4fb770ef35bb, unit_74a9ef478e7d, unit_978244ecfe9e, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052 = True
    with state._heap.frame(state, (local_t2p_l14072_271744af41_0, local_t2p_l14073_c266697456_1, local_t2p_l14074_1c454c851a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l14075_f9d6fd9455_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l14075_f9d6fd9455_4)
                    value_7 = value_6
                local_t2p_l14076_503f463864_7 = value_7
                _roots.scopes[-1].append(local_t2p_l14076_503f463864_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l14073_c266697456_1.get()
                local_t2p_l14077_4511ae2237_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_11 = local_t2p_l14077_4511ae2237_9
                        value_12 = local_t2p_l14074_1c454c851a_2.get()
                        value_13 = value_11 < value_12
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
                            value_15 = local_t2p_l14072_271744af41_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = local_t2p_l14077_4511ae2237_9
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
                            local_t2p_l14078_474f14cb9f_22 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_24 = local_t2p_l14077_4511ae2237_9
                            value_25 = value_24 + 1.0
                            local_t2p_l14077_4511ae2237_9 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_26 = local_t2p_l14078_474f14cb9f_22
                            value_27 = value_26 == 92.0
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l14077_4511ae2237_9
                                    value_29 = local_t2p_l14074_1c454c851a_2.get()
                                    value_30 = value_28 >= value_29
                                    value_31 = value_30
                                    if not value_30:
                                        value_32 = local_t2p_l14072_271744af41_0.get()
                                        _stmt_stack[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                        _stmt_stack[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l14077_4511ae2237_9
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
                                        value_40 = value_39 != 117.0
                                        value_31 = value_40
                                    if value_31:
                                        def value_41():
                                            nonlocal local_t2p_l14077_4511ae2237_9, local_t2p_l14078_474f14cb9f_22
                                            _stmt_stack.append([])
                                            try:
                                                value_42 = local_t2p_l14072_271744af41_0.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell("Invalid capture group name")
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_43, value_44)
                                                _stmt_stack[-1].append(value_45)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                return ("",)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_41()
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
                                try:
                                    value_46 = local_t2p_l14077_4511ae2237_9
                                    value_47 = value_46 + 1.0
                                    local_t2p_l14077_4511ae2237_9 = value_47
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l14078_474f14cb9f_22 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_48 = local_t2p_l14077_4511ae2237_9
                                    value_49 = local_t2p_l14074_1c454c851a_2.get()
                                    value_50 = value_48 < value_49
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l14072_271744af41_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                                        _stmt_stack[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l14077_4511ae2237_9
                                        value_57 = value_56
                                        if math.isnan(value_57):
                                            value_57 = 0
                                        elif math.isinf(value_57):
                                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                        else:
                                            value_57 = int(value_57)
                                        value_58 = int(value_57) & ((1 << 64) - 1)
                                        if value_58 < 0 or value_58 >= len(value_55.cells):
                                            raise PortableFault(1, None)
                                        value_59 = value_55.cells[value_58].get()
                                        value_60 = value_59 == 123.0
                                        value_51 = value_60
                                    if value_51:
                                        def value_61():
                                            nonlocal local_t2p_l14077_4511ae2237_9, local_t2p_l14078_474f14cb9f_22
                                            try:
                                                value_62 = local_t2p_l14077_4511ae2237_9
                                                value_63 = value_62 + 1.0
                                                local_t2p_l14077_4511ae2237_9 = value_63
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_64 = local_t2p_l14077_4511ae2237_9
                                                local_t2p_l14079_5883932959_64 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l14077_4511ae2237_9
                                                        value_67 = local_t2p_l14074_1c454c851a_2.get()
                                                        value_68 = value_66 < value_67
                                                        value_69 = value_68
                                                        if value_68:
                                                            value_70 = local_t2p_l14072_271744af41_0.get()
                                                            _stmt_stack[-1].append(value_70)
                                                            if value_70 is None:
                                                                raise PortableFault(1, None)
                                                            value_71 = value_70.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                                            _stmt_stack[-1].append(value_72)
                                                            if value_72 is None:
                                                                raise PortableFault(1, None)
                                                            value_73 = value_72.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = local_t2p_l14077_4511ae2237_9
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
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_78)
                                                            value_69 = value_79
                                                        value_80 = value_69
                                                    if not value_80:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_81 = local_t2p_l14078_474f14cb9f_22
                                                            value_82 = value_81 * 16.0
                                                            value_83 = local_t2p_l14072_271744af41_0.get()
                                                            _stmt_stack[-1].append(value_83)
                                                            if value_83 is None:
                                                                raise PortableFault(1, None)
                                                            value_84 = value_83.get()
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                                            _stmt_stack[-1].append(value_85)
                                                            if value_85 is None:
                                                                raise PortableFault(1, None)
                                                            value_86 = value_85.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = local_t2p_l14077_4511ae2237_9
                                                            value_88 = value_87
                                                            if math.isnan(value_88):
                                                                value_88 = 0
                                                            elif math.isinf(value_88):
                                                                value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                                            else:
                                                                value_88 = int(value_88)
                                                            value_89 = int(value_88) & ((1 << 64) - 1)
                                                            if value_89 < 0 or value_89 >= len(value_86.cells):
                                                                raise PortableFault(1, None)
                                                            value_90 = value_86.cells[value_89].get()
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_91)
                                                            value_93 = value_82 + value_92
                                                            local_t2p_l14078_474f14cb9f_22 = value_93
                                                        try:
                                                            value_94 = local_t2p_l14077_4511ae2237_9
                                                            value_95 = value_94 + 1.0
                                                            local_t2p_l14077_4511ae2237_9 = value_95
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
                                            with _roots.heap.statement_context:
                                                value_96 = local_t2p_l14077_4511ae2237_9
                                                value_97 = local_t2p_l14079_5883932959_64
                                                value_98 = value_96 == value_97
                                                value_99 = value_98
                                                if not value_98:
                                                    value_100 = local_t2p_l14077_4511ae2237_9
                                                    value_101 = local_t2p_l14074_1c454c851a_2.get()
                                                    value_102 = value_100 >= value_101
                                                    value_99 = value_102
                                                value_103 = value_99
                                                if not value_99:
                                                    value_104 = local_t2p_l14072_271744af41_0.get()
                                                    _stmt_stack[-1].append(value_104)
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                                                    _stmt_stack[-1].append(value_106)
                                                    if value_106 is None:
                                                        raise PortableFault(1, None)
                                                    value_107 = value_106.get()
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l14077_4511ae2237_9
                                                    value_109 = value_108
                                                    if math.isnan(value_109):
                                                        value_109 = 0
                                                    elif math.isinf(value_109):
                                                        value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                    else:
                                                        value_109 = int(value_109)
                                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                                    if value_110 < 0 or value_110 >= len(value_107.cells):
                                                        raise PortableFault(1, None)
                                                    value_111 = value_107.cells[value_110].get()
                                                    value_112 = value_111 != 125.0
                                                    value_103 = value_112
                                                value_113 = value_103
                                                if not value_103:
                                                    value_114 = local_t2p_l14078_474f14cb9f_22
                                                    value_115 = value_114 > 1114111.0
                                                    value_113 = value_115
                                                if value_113:
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l14072_271744af41_0.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell("Invalid capture group name")
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_117, value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.statement_context:
                                                        return ("",)
                                                else:
                                                    pass
                                            try:
                                                value_120 = local_t2p_l14077_4511ae2237_9
                                                value_121 = value_120 + 1.0
                                                local_t2p_l14077_4511ae2237_9 = value_121
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_61()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_122():
                                            nonlocal local_t2p_l14077_4511ae2237_9, local_t2p_l14078_474f14cb9f_22
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l14080_ed8c21d643_122 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_124 = local_t2p_l14080_ed8c21d643_122
                                                            value_125 = value_124 < 4.0
                                                            value_126 = value_125
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_126:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_127 = local_t2p_l14077_4511ae2237_9
                                                                value_128 = local_t2p_l14074_1c454c851a_2.get()
                                                                value_129 = value_127 >= value_128
                                                                value_130 = value_129
                                                                if not value_129:
                                                                    value_131 = local_t2p_l14072_271744af41_0.get()
                                                                    _stmt_stack[-1].append(value_131)
                                                                    if value_131 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_132 = value_131.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                                                                    _stmt_stack[-1].append(value_133)
                                                                    if value_133 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_134 = value_133.get()
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = local_t2p_l14077_4511ae2237_9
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
                                                                    value_139 = _Cell(value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_139)
                                                                    value_141 = not (value_140)
                                                                    value_130 = value_141
                                                                if value_130:
                                                                    with _roots.heap.statement_context:
                                                                        value_142 = local_t2p_l14072_271744af41_0.get()
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = _Cell("Invalid capture group name")
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_143, value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                    with _roots.heap.statement_context:
                                                                        return ("",)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_146 = local_t2p_l14078_474f14cb9f_22
                                                                value_147 = value_146 * 16.0
                                                                value_148 = local_t2p_l14072_271744af41_0.get()
                                                                _stmt_stack[-1].append(value_148)
                                                                if value_148 is None:
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_148.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                                _stmt_stack[-1].append(value_150)
                                                                if value_150 is None:
                                                                    raise PortableFault(1, None)
                                                                value_151 = value_150.get()
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = local_t2p_l14077_4511ae2237_9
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
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_156)
                                                                value_158 = value_147 + value_157
                                                                local_t2p_l14078_474f14cb9f_22 = value_158
                                                            try:
                                                                value_159 = local_t2p_l14077_4511ae2237_9
                                                                value_160 = value_159 + 1.0
                                                                local_t2p_l14077_4511ae2237_9 = value_160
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
                                                                value_161 = local_t2p_l14080_ed8c21d643_122
                                                                value_162 = value_161 + 1.0
                                                                local_t2p_l14080_ed8c21d643_122 = value_162
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        _forwarded = value_122()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_163 = local_t2p_l14078_474f14cb9f_22
                            value_164 = value_163 > 127.0
                            if value_164:
                                _stmt_stack.append([])
                                try:
                                    value_165 = _Cell("t2p: non-ASCII regular expression group identifiers are not translated yet")
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_165)
                                    _stmt_stack[-1].append(value_166)
                                except (_Return, _Thrown) as _stmt_error:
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
                        try:
                            value_167 = local_t2p_l14078_474f14cb9f_22
                            value_168 = value_167 >= 65.0
                            value_169 = value_168
                            if value_168:
                                value_170 = local_t2p_l14078_474f14cb9f_22
                                value_171 = value_170 <= 90.0
                                value_169 = value_171
                            value_172 = value_169
                            if not value_169:
                                value_173 = local_t2p_l14078_474f14cb9f_22
                                value_174 = value_173 >= 97.0
                                value_175 = value_174
                                if value_174:
                                    value_176 = local_t2p_l14078_474f14cb9f_22
                                    value_177 = value_176 <= 122.0
                                    value_175 = value_177
                                value_172 = value_175
                            value_178 = value_172
                            if not value_172:
                                value_179 = local_t2p_l14078_474f14cb9f_22
                                value_180 = value_179 == 36.0
                                value_178 = value_180
                            value_181 = value_178
                            if not value_178:
                                value_182 = local_t2p_l14078_474f14cb9f_22
                                value_183 = value_182 == 95.0
                                value_181 = value_183
                            local_t2p_l14081_7d139ef077_183 = value_181
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_185 = local_t2p_l14081_7d139ef077_183
                            value_186 = not (value_185)
                            value_187 = value_186
                            if value_186:
                                value_188 = local_t2p_l14076_503f463864_7
                                if value_188 is None:
                                    raise PortableFault(1, None)
                                value_189 = value_188.get()
                                _stmt_stack[-1].append(value_189)
                                value_190 = len(value_189.cells)
                                value_191 = int(value_190) & ((1 << 64) - 1)
                                value_192 = float(value_191)
                                value_193 = value_192 > 0.0
                                value_194 = value_193
                                if value_193:
                                    value_195 = local_t2p_l14078_474f14cb9f_22
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_196)
                                    value_194 = value_197
                                value_198 = not (value_194)
                                value_187 = value_198
                            if value_187:
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l14072_271744af41_0.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell("Invalid capture group name")
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_200, value_201)
                                    _stmt_stack[-1].append(value_202)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_203 = local_t2p_l14076_503f463864_7
                            if value_203 is None:
                                raise PortableFault(1, None)
                            value_204 = value_203.get()
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l14078_474f14cb9f_22
                            value_206 = value_204.capacity
                            try:
                                value_204.cells.append(_Cell(value_205))
                                value_207 = len(value_204.cells)
                                value_204.capacity = value_206 if value_207 <= value_206 else max(value_207, max(1, value_206 * 2))
                                if value_204.capacity != value_206:
                                    value_204.owner = object()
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l14076_503f463864_7
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208.get()
                _stmt_stack[-1].append(value_209)
                value_210 = len(value_209.cells)
                value_211 = int(value_210) & ((1 << 64) - 1)
                value_212 = float(value_211)
                value_213 = value_212 == 0.0
                if value_213:
                    _stmt_stack.append([])
                    try:
                        value_214 = local_t2p_l14072_271744af41_0.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("Invalid capture group name")
                        _stmt_stack[-1].append(value_216)
                        value_217 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_215, value_216)
                        _stmt_stack[-1].append(value_217)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_218 = local_t2p_l14076_503f463864_7
                if value_218 is None:
                    raise PortableFault(1, None)
                value_219 = value_218.get()
                _stmt_stack[-1].append(value_219)
                value_220 = 0.0
                if math.isnan(value_220):
                    value_220 = 0
                elif math.isinf(value_220):
                    value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                else:
                    value_220 = int(value_220)
                value_221 = int(value_220) & ((1 << 64) - 1)
                value_222 = local_t2p_l14076_503f463864_7
                if value_222 is None:
                    raise PortableFault(1, None)
                value_223 = value_222.get()
                _stmt_stack[-1].append(value_223)
                value_224 = len(value_223.cells)
                value_225 = int(value_224) & ((1 << 64) - 1)
                value_226 = float(value_225)
                value_227 = value_226
                if math.isnan(value_227):
                    value_227 = 0
                elif math.isinf(value_227):
                    value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                else:
                    value_227 = int(value_227)
                value_228 = int(value_227) & ((1 << 64) - 1)
                if value_221 < 0 or value_228 < value_221 or value_228 > len(value_219.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_229 = _roots.keep(bytearray())
                for value_230 in range(value_221, value_228):
                    value_231 = _roots.keep(value_219.cells[value_230].get())
                    if not (0 <= value_231 <= 65535) or int(value_231) != value_231:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_232 = int(value_231)
                    value_229.append(value_232 & 255)
                    value_229.append(value_232 >> 8)
                try:
                    value_233 = value_229.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_233
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c = False
def fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c(state, local_t2p_l14247_6967dc9dac_0, local_t2p_l14248_22f5598422_1):
    "Generated function: fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c"
    global _linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c, unit_8464c6923070, unit_e9a86ac3d944, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c = True
    with state._heap.frame(state, (local_t2p_l14247_6967dc9dac_0, local_t2p_l14248_22f5598422_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l14247_6967dc9dac_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l14247_6967dc9dac_0.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                    value_6 = value_9
                local_t2p_l14249_b03659d5be_9 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14249_b03659d5be_9
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l14247_6967dc9dac_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_14)
                    value_16 = value_15 == 80.0
                    value_12 = value_16
                local_t2p_l14250_4d756fd0c3_16 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l14247_6967dc9dac_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                local_t2p_l14251_8fe321521f_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l14247_6967dc9dac_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l14248_22f5598422_1.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_efc399a19347.fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2(state, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l14252_e1f06037ea_26 = value_26
                _roots.scopes[-1].append(local_t2p_l14252_e1f06037ea_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l14249_b03659d5be_9
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l14247_6967dc9dac_0.get()
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                    value_33 = local_t2p_l14251_8fe321521f_20
                    value_34 = value_33 + 8.0
                    value_35 = value_32 == value_34
                    value_29 = value_35
                value_36 = value_29
                if value_29:
                    value_37 = local_t2p_l14247_6967dc9dac_0.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    _stmt_stack[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l14251_8fe321521f_20
                    value_42 = value_41 + 2.0
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = local_t2p_l14247_6967dc9dac_0.get()
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                    value_48 = value_47 - 1.0
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_44 < 0 or value_50 < value_44 or value_50 > len(value_40.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_51 = _roots.keep(bytearray())
                    for value_52 in range(value_44, value_50):
                        value_53 = _roots.keep(value_40.cells[value_52].get())
                        if not (0 <= value_53 <= 65535) or int(value_53) != value_53:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_54 = int(value_53)
                        value_51.append(value_54 & 255)
                        value_51.append(value_54 >> 8)
                    try:
                        value_55 = value_51.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_56 = value_55 == "ASCII"
                    value_36 = value_56
                if value_36:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_57 = _Cell(3.0)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(1.0)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l14250_4d756fd0c3_16
                                if value_59:
                                    value_60 = 1.0
                                else:
                                    value_60 = 0.0
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(0.0)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(127.0)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _roots.keep(_Vector([value_57, value_58, value_61, value_62, value_63], 5))
                                local_t2p_l14253_330dd15b52_64 = _roots.bind(_Cell(value_64))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = _roots.keep(local_t2p_l14253_330dd15b52_64)
                            value_67 = value_66
                        _roots.operands[0].append(value_67)
                        return value_67
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l14247_6967dc9dac_0.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14252_e1f06037ea_26
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l14250_4d756fd0c3_16
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_69, value_71, value_73)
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

_linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755 = False
def fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755(state, local_t2p_l14514_0f56043650_0, local_t2p_l14515_cfac595f81_1, local_t2p_l14516_a8a349577c_2, local_t2p_l14517_269fcec0e8_3):
    "Generated function: fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755"
    global _linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755 = True
    with state._heap.frame(state, (local_t2p_l14514_0f56043650_0, local_t2p_l14515_cfac595f81_1, local_t2p_l14516_a8a349577c_2, local_t2p_l14517_269fcec0e8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l14518_65cc8997cc_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l14518_65cc8997cc_5)
                    value_8 = value_7
                local_t2p_l14519_dd3dcad200_8 = value_8
                _roots.scopes[-1].append(local_t2p_l14519_dd3dcad200_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14520_260afc195a_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l14520_260afc195a_9
                            value_12 = value_11 * 2.0
                            value_13 = local_t2p_l14517_269fcec0e8_3.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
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
                                value_20 = local_t2p_l14517_269fcec0e8_3.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l14520_260afc195a_9
                                value_23 = value_22 * 2.0
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_21.cells[value_25].get()
                                value_27 = value_26 < 0.0
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l14517_269fcec0e8_3.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l14520_260afc195a_9
                                    value_32 = value_31 * 2.0
                                    value_33 = value_32 + 1.0
                                    value_34 = value_33
                                    if math.isnan(value_34):
                                        value_34 = 0
                                    elif math.isinf(value_34):
                                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                    else:
                                        value_34 = int(value_34)
                                    value_35 = int(value_34) & ((1 << 64) - 1)
                                    if value_35 < 0 or value_35 >= len(value_30.cells):
                                        raise PortableFault(1, None)
                                    value_36 = value_30.cells[value_35].get()
                                    value_37 = value_36 < 0.0
                                    value_28 = value_37
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l14519_dd3dcad200_8
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = value_39.capacity
                                        try:
                                            value_39.cells.append(_Cell(value_40))
                                            value_42 = len(value_39.cells)
                                            value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                            if value_39.capacity != value_41:
                                                value_39.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    with _roots.heap.statement_context:
                                        value_43 = local_t2p_l14519_dd3dcad200_8
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l14515_cfac595f81_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l14517_269fcec0e8_3.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l14520_260afc195a_9
                                        value_50 = value_49 * 2.0
                                        value_51 = value_50
                                        if math.isnan(value_51):
                                            value_51 = 0
                                        elif math.isinf(value_51):
                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                        else:
                                            value_51 = int(value_51)
                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                        if value_52 < 0 or value_52 >= len(value_48.cells):
                                            raise PortableFault(1, None)
                                        value_53 = value_48.cells[value_52].get()
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l14517_269fcec0e8_3.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l14520_260afc195a_9
                                        value_58 = value_57 * 2.0
                                        value_59 = value_58 + 1.0
                                        value_60 = value_59
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_61 >= len(value_56.cells):
                                            raise PortableFault(1, None)
                                        value_62 = value_56.cells[value_61].get()
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947(state, value_46, value_54, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = value_44.capacity
                                        try:
                                            value_44.cells.append(_Cell(value_64))
                                            value_66 = len(value_44.cells)
                                            value_44.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                                            if value_44.capacity != value_65:
                                                value_44.owner = object()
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
                                value_67 = local_t2p_l14520_260afc195a_9
                                value_68 = value_67 + 1.0
                                local_t2p_l14520_260afc195a_9 = value_68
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
                value_69 = local_t2p_l14519_dd3dcad200_8
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l14521_1b2e7b7374_71 = value_71
                _roots.scopes[-1].append(local_t2p_l14521_1b2e7b7374_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l14521_1b2e7b7374_71
                value_74 = _storage._copy_722c8d56560652(value_73, False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("index")
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l14517_269fcec0e8_3.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = 0.0
                if math.isnan(value_79):
                    value_79 = 0
                elif math.isinf(value_79):
                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                else:
                    value_79 = int(value_79)
                value_80 = int(value_79) & ((1 << 64) - 1)
                if value_80 < 0 or value_80 >= len(value_78.cells):
                    raise PortableFault(1, None)
                value_81 = value_78.cells[value_80].get()
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_75, value_76, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l14521_1b2e7b7374_71
                value_87 = _storage._copy_722c8d56560652(value_86, False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("input")
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l14516_a8a349577c_2.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _storage._copy_722c8d56560652(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, value_89, value_92)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14522_43408d0302_93 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14523_e0b9d428f1_94 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_96 = local_t2p_l14523_e0b9d428f1_94
                            value_97 = local_t2p_l14514_0f56043650_0.get()
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97.get()
                            value_99 = (value_98._fields[6].get() if value_98._addressed & (1 << 6) else value_98._fields[6])
                            if value_99 is None:
                                raise PortableFault(1, None)
                            value_100 = value_99.get()
                            value_101 = len(value_100.cells)
                            value_102 = int(value_101) & ((1 << 64) - 1)
                            value_103 = float(value_102)
                            value_104 = value_96 < value_103
                            value_105 = value_104
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_105:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l14514_0f56043650_0.get()
                                _stmt_stack[-1].append(value_106)
                                if value_106 is None:
                                    raise PortableFault(1, None)
                                value_107 = value_106.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = (value_107._fields[6].get() if value_107._addressed & (1 << 6) else value_107._fields[6])
                                _stmt_stack[-1].append(value_108)
                                if value_108 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_108.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l14523_e0b9d428f1_94
                                value_111 = value_110
                                if math.isnan(value_111):
                                    value_111 = 0
                                elif math.isinf(value_111):
                                    value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                else:
                                    value_111 = int(value_111)
                                value_112 = int(value_111) & ((1 << 64) - 1)
                                if value_112 < 0 or value_112 >= len(value_109.cells):
                                    raise PortableFault(1, None)
                                value_113 = value_109.cells[value_112].get()
                                value_114 = value_113 != ""
                                if value_114:
                                    try:
                                        local_t2p_l14522_43408d0302_93 = True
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
                                value_115 = local_t2p_l14523_e0b9d428f1_94
                                value_116 = value_115 + 1.0
                                local_t2p_l14523_e0b9d428f1_94 = value_116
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
                value_117 = local_t2p_l14521_1b2e7b7374_71
                value_118 = _storage._copy_722c8d56560652(value_117, False)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("groups")
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l14514_0f56043650_0.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l14519_dd3dcad200_8
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l14522_43408d0302_93
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc(state, value_122, value_124, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_119, value_120, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l14514_0f56043650_0.get()
                _stmt_stack[-1].append(value_130)
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130.get()
                _stmt_stack[-1].append(value_131)
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                if value_132:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_133 = _Vector([], 0)
                                    local_t2p_l14524_5c9c37755e_133 = _roots.bind(_Cell(value_133))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = _roots.keep(local_t2p_l14524_5c9c37755e_133)
                                value_136 = value_135
                            local_t2p_l14525_ce231ad2d8_136 = _roots.bind(_Cell(value_136))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l14526_2afec2704e_137 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_139 = local_t2p_l14526_2afec2704e_137
                                        value_140 = local_t2p_l14517_269fcec0e8_3.get()
                                        if value_140 is None:
                                            raise PortableFault(1, None)
                                        value_141 = value_140.get()
                                        value_142 = len(value_141.cells)
                                        value_143 = int(value_142) & ((1 << 64) - 1)
                                        value_144 = float(value_143)
                                        value_145 = value_139 < value_144
                                        value_146 = value_145
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_146:
                                        break
                                    try:
                                        def value_147():
                                            nonlocal local_t2p_l14522_43408d0302_93, local_t2p_l14526_2afec2704e_137
                                            with _roots.heap.statement_context:
                                                value_148 = local_t2p_l14517_269fcec0e8_3.get()
                                                _stmt_stack[-1].append(value_148)
                                                if value_148 is None:
                                                    raise PortableFault(1, None)
                                                value_149 = value_148.get()
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = local_t2p_l14526_2afec2704e_137
                                                value_151 = value_150
                                                if math.isnan(value_151):
                                                    value_151 = 0
                                                elif math.isinf(value_151):
                                                    value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                                else:
                                                    value_151 = int(value_151)
                                                value_152 = int(value_151) & ((1 << 64) - 1)
                                                if value_152 < 0 or value_152 >= len(value_149.cells):
                                                    raise PortableFault(1, None)
                                                value_153 = value_149.cells[value_152].get()
                                                value_154 = value_153 < 0.0
                                                value_155 = value_154
                                                if not value_154:
                                                    value_156 = local_t2p_l14517_269fcec0e8_3.get()
                                                    _stmt_stack[-1].append(value_156)
                                                    if value_156 is None:
                                                        raise PortableFault(1, None)
                                                    value_157 = value_156.get()
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = local_t2p_l14526_2afec2704e_137
                                                    value_159 = value_158 + 1.0
                                                    value_160 = value_159
                                                    if math.isnan(value_160):
                                                        value_160 = 0
                                                    elif math.isinf(value_160):
                                                        value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                                    else:
                                                        value_160 = int(value_160)
                                                    value_161 = int(value_160) & ((1 << 64) - 1)
                                                    if value_161 < 0 or value_161 >= len(value_157.cells):
                                                        raise PortableFault(1, None)
                                                    value_162 = value_157.cells[value_161].get()
                                                    value_163 = value_162 < 0.0
                                                    value_155 = value_163
                                                if value_155:
                                                    with _roots.heap.statement_context:
                                                        value_164 = local_t2p_l14525_ce231ad2d8_136.get()
                                                        _stmt_stack[-1].append(value_164)
                                                        if value_164 is None:
                                                            raise PortableFault(1, None)
                                                        value_165 = value_164.get()
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = value_165.capacity
                                                        try:
                                                            value_165.cells.append(_Cell(value_166))
                                                            value_168 = len(value_165.cells)
                                                            value_165.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                                                            if value_165.capacity != value_167:
                                                                value_165.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_169 = local_t2p_l14525_ce231ad2d8_136.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        if value_169 is None:
                                                            raise PortableFault(1, None)
                                                        value_170 = value_169.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_171 = local_t2p_l14517_269fcec0e8_3.get()
                                                                if value_171 is None:
                                                                    raise PortableFault(1, None)
                                                                value_172 = value_171.get()
                                                                value_173 = local_t2p_l14526_2afec2704e_137
                                                                value_174 = value_173
                                                                if math.isnan(value_174):
                                                                    value_174 = 0
                                                                elif math.isinf(value_174):
                                                                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                                                else:
                                                                    value_174 = int(value_174)
                                                                value_175 = int(value_174) & ((1 << 64) - 1)
                                                                if value_175 < 0 or value_175 >= len(value_172.cells):
                                                                    raise PortableFault(1, None)
                                                                value_176 = value_172.cells[value_175].get()
                                                                value_177 = value_176
                                                                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_177,))
                                                                value_179 = _Cell(value_178)
                                                                value_180 = local_t2p_l14517_269fcec0e8_3.get()
                                                                if value_180 is None:
                                                                    raise PortableFault(1, None)
                                                                value_181 = value_180.get()
                                                                value_182 = local_t2p_l14526_2afec2704e_137
                                                                value_183 = value_182 + 1.0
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
                                                                value_187 = value_186
                                                                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_187,))
                                                                value_189 = _Cell(value_188)
                                                                value_190 = _Vector([value_179, value_189], 2)
                                                                local_t2p_l14527_0060b03081_190 = _roots.bind(_Cell(value_190))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_192 = _roots.keep(local_t2p_l14527_0060b03081_190)
                                                            value_193 = value_192
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = value_170.capacity
                                                        try:
                                                            value_170.cells.append(_Cell(value_195))
                                                            value_197 = len(value_170.cells)
                                                            value_170.capacity = value_196 if value_197 <= value_196 else max(value_197, max(1, value_196 * 2))
                                                            if value_170.capacity != value_196:
                                                                value_170.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                        value_147()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_198():
                                            nonlocal local_t2p_l14522_43408d0302_93, local_t2p_l14526_2afec2704e_137
                                            try:
                                                value_199 = local_t2p_l14526_2afec2704e_137
                                                value_200 = value_199 + 2.0
                                                local_t2p_l14526_2afec2704e_137 = value_200
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_198()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_201 = local_t2p_l14525_ce231ad2d8_136.get()
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_202)
                            _stmt_stack[-1].append(value_203)
                            local_t2p_l14528_feba2a7ced_203 = value_203
                            _roots.scopes[-1].append(local_t2p_l14528_feba2a7ced_203)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_205 = local_t2p_l14528_feba2a7ced_203
                            value_206 = _storage._copy_722c8d56560652(value_205, False)
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell("groups")
                            _stmt_stack[-1].append(value_208)
                            value_209 = local_t2p_l14514_0f56043650_0.get()
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = local_t2p_l14525_ce231ad2d8_136.get()
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = local_t2p_l14522_43408d0302_93
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc(state, value_210, value_212, value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_207, value_208, value_216)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_218 = local_t2p_l14521_1b2e7b7374_71
                            value_219 = _storage._copy_722c8d56560652(value_218, False)
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell("indices")
                            _stmt_stack[-1].append(value_221)
                            value_222 = local_t2p_l14528_feba2a7ced_203
                            value_223 = _storage._copy_722c8d56560652(value_222, False)
                            _stmt_stack[-1].append(value_223)
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_220, value_221, value_224)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_226 = local_t2p_l14521_1b2e7b7374_71
                value_227 = _storage._copy_722c8d56560652(value_226, False)
                _roots.operands[0].append(value_227)
                return value_227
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087 = False
def fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087 = True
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
                value_3 = _Cell("hasIndices")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get hasIndices")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("d")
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

def fn_t2p_rt_regexp_ts_unicodeFoldRows_2223____ac6cd7f36b(state):
    "Generated function: fn_t2p_rt_regexp_ts_unicodeFoldRows_2223____ac6cd7f36b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71411_c53cce20d5_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71411_c53cce20d5_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5 = False
def fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7 = False
def fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_9aca442228 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_9aca442228(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_9aca442228"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_9aca442228, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_9aca442228:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_9aca442228 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_compiledFlags_2188___in_cc29effa3a(state)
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
