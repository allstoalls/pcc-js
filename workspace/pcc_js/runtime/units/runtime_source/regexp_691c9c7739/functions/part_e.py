# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505 = False
def fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505"
    global _linked_fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 4
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l4_683efe3e44_0.get()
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
                        value_16 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[11].get() if value_17._addressed & (1 << 11) else value_17._fields[11])
                        value_19 = value_18 + ": "
                        value_20 = local_t2p_l5_b0cb50bf84_1.get()
                        value_21 = value_20 + ""
                        value_22 = value_19 + value_21
                        value_23 = value_15 + value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_9, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_26)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_35 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[10].get() if value_36._addressed & (1 << 10) else value_36._fields[10])
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_34, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l7_cf2c831fd4_39 = value_39
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l7_cf2c831fd4_39
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[11].get() if value_44._addressed & (1 << 11) else value_44._fields[11])
                value_46 = "/" + value_45
                value_47 = local_t2p_l5_b0cb50bf84_1.get()
                value_48 = value_47 + ""
                value_49 = ": " + value_48
                value_50 = value_46 + value_49
                value_51 = value_50
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                _stmt_stack[-1].append(value_52)
                state._heap.poll()
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_42, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l8_73d7c64049_54 = value_54
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l9_48b1474cb7_59 = value_59
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l9_48b1474cb7_59
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("message")
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l8_73d7c64049_54
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_62, value_63, value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l9_48b1474cb7_59
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_68)
                _stmt_stack[-1].append(value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_70 = _Vector([], 0)
                        local_t2p_l10_bfb1783f2d_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l10_bfb1783f2d_70)
                    value_73 = value_72
                _roots.operands[0].append(value_73)
                return value_73
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c = False
def fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c(state, local_t2p_l122_6062ad4e09_0):
    "Generated function: fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c"
    global _linked_fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c, unit_74a9ef478e7d, unit_881de94e997a, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l122_6062ad4e09_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                local_t2p_l123_b768544202_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l122_6062ad4e09_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                local_t2p_l124_90f030d837_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l122_6062ad4e09_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                local_t2p_l125_dfc203f750_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l126_a538c967b7_13 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l127_ca7e0756c7_14 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l128_3a025aedb1_15 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l129_56603719a4_16 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = True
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
                                value_19 = local_t2p_l126_a538c967b7_13
                                value_20 = value_19
                                if value_19:
                                    value_21 = local_t2p_l122_6062ad4e09_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(45.0)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_22, value_23)
                                    value_20 = value_24
                                if value_20:
                                    try:
                                        local_t2p_l126_a538c967b7_13 = False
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l122_6062ad4e09_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_26)
                                local_t2p_l130_57da4bd172_27 = value_27
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l130_57da4bd172_27
                                value_30 = value_29 != 105.0
                                value_31 = value_30
                                if value_30:
                                    value_32 = local_t2p_l130_57da4bd172_27
                                    value_33 = value_32 != 109.0
                                    value_31 = value_33
                                value_34 = value_31
                                if value_31:
                                    value_35 = local_t2p_l130_57da4bd172_27
                                    value_36 = value_35 != 115.0
                                    value_34 = value_36
                                if value_34:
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
                                value_37 = local_t2p_l130_57da4bd172_27
                                value_38 = value_37 == 105.0
                                value_39 = value_38
                                if value_38:
                                    value_40 = local_t2p_l127_ca7e0756c7_14
                                    value_39 = value_40
                                value_41 = value_39
                                if not value_39:
                                    value_42 = local_t2p_l130_57da4bd172_27
                                    value_43 = value_42 == 109.0
                                    value_44 = value_43
                                    if value_43:
                                        value_45 = local_t2p_l128_3a025aedb1_15
                                        value_44 = value_45
                                    value_41 = value_44
                                value_46 = value_41
                                if not value_41:
                                    value_47 = local_t2p_l130_57da4bd172_27
                                    value_48 = value_47 == 115.0
                                    value_49 = value_48
                                    if value_48:
                                        value_50 = local_t2p_l129_56603719a4_16
                                        value_49 = value_50
                                    value_46 = value_49
                                if value_46:
                                    _stmt_stack.append([])
                                    try:
                                        value_51 = local_t2p_l122_6062ad4e09_0.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell("Repeated flag in flag group")
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_52, value_53)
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
                            try:
                                value_55 = None
                                try:
                                    value_57 = local_t2p_l122_6062ad4e09_0.get()
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    value_56 = value_58
                                except PortableFault as value_59:
                                    value_55 = value_59
                                    value_56 = None
                                value_60 = local_t2p_l122_6062ad4e09_0.get()
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                value_63 = value_62 + 1.0
                                if value_55 is not None:
                                    raise value_55
                                value_56._cell(1).value = value_63
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_64 = local_t2p_l130_57da4bd172_27
                                value_65 = value_64 == 105.0
                                if value_65:
                                    try:
                                        local_t2p_l127_ca7e0756c7_14 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_66 = None
                                        try:
                                            value_68 = local_t2p_l122_6062ad4e09_0.get()
                                            if value_68 is None:
                                                raise PortableFault(1, None)
                                            value_69 = value_68.get()
                                            value_67 = value_69
                                        except PortableFault as value_70:
                                            value_66 = value_70
                                            value_67 = None
                                        value_71 = local_t2p_l126_a538c967b7_13
                                        if value_66 is not None:
                                            raise value_66
                                        value_67._cell(4).value = value_71
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l130_57da4bd172_27
                                        value_73 = value_72 == 109.0
                                        if value_73:
                                            def value_74():
                                                nonlocal local_t2p_l123_b768544202_4, local_t2p_l124_90f030d837_8, local_t2p_l125_dfc203f750_12, local_t2p_l126_a538c967b7_13, local_t2p_l127_ca7e0756c7_14, local_t2p_l128_3a025aedb1_15, local_t2p_l129_56603719a4_16, local_t2p_l130_57da4bd172_27
                                                try:
                                                    local_t2p_l128_3a025aedb1_15 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_75 = None
                                                    try:
                                                        value_77 = local_t2p_l122_6062ad4e09_0.get()
                                                        if value_77 is None:
                                                            raise PortableFault(1, None)
                                                        value_78 = value_77.get()
                                                        value_76 = value_78
                                                    except PortableFault as value_79:
                                                        value_75 = value_79
                                                        value_76 = None
                                                    value_80 = local_t2p_l126_a538c967b7_13
                                                    if value_75 is not None:
                                                        raise value_75
                                                    value_76._cell(6).value = value_80
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_74()
                                        else:
                                            def value_81():
                                                nonlocal local_t2p_l123_b768544202_4, local_t2p_l124_90f030d837_8, local_t2p_l125_dfc203f750_12, local_t2p_l126_a538c967b7_13, local_t2p_l127_ca7e0756c7_14, local_t2p_l128_3a025aedb1_15, local_t2p_l129_56603719a4_16, local_t2p_l130_57da4bd172_27
                                                try:
                                                    local_t2p_l129_56603719a4_16 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_82 = None
                                                    try:
                                                        value_84 = local_t2p_l122_6062ad4e09_0.get()
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        value_83 = value_85
                                                    except PortableFault as value_86:
                                                        value_82 = value_86
                                                        value_83 = None
                                                    value_87 = local_t2p_l126_a538c967b7_13
                                                    if value_82 is not None:
                                                        raise value_82
                                                    value_83._cell(5).value = value_87
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_81()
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
                value_88 = local_t2p_l127_ca7e0756c7_14
                value_89 = not (value_88)
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l128_3a025aedb1_15
                    value_92 = not (value_91)
                    value_90 = value_92
                value_93 = value_90
                if value_90:
                    value_94 = local_t2p_l129_56603719a4_16
                    value_95 = not (value_94)
                    value_93 = value_95
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("Invalid flag group")
                        _stmt_stack[-1].append(value_98)
                        value_99 = fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_97, value_98)
                        _stmt_stack[-1].append(value_99)
                        _roots.operands[0].append(value_99)
                        return value_99
                    except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(58.0)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_101, value_102)
                value_104 = not (value_103)
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("Invalid group")
                        _stmt_stack[-1].append(value_107)
                        value_108 = fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_106, value_107)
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
                value_109 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, value_110)
                _stmt_stack[-1].append(value_111)
                local_t2p_l131_8161343142_111 = value_111
                _roots.scopes[-1].append(local_t2p_l131_8161343142_111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(41.0)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_114, value_115)
                value_117 = not (value_116)
                if value_117:
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("Unterminated group")
                        _stmt_stack[-1].append(value_120)
                        value_121 = fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_119, value_120)
                        _stmt_stack[-1].append(value_121)
                        _roots.operands[0].append(value_121)
                        return value_121
                    except (_Return, _Thrown) as _stmt_error:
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
                value_122 = None
                try:
                    value_124 = local_t2p_l122_6062ad4e09_0.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    value_123 = value_125
                except PortableFault as value_126:
                    value_122 = value_126
                    value_123 = None
                value_127 = local_t2p_l123_b768544202_4
                if value_122 is not None:
                    raise value_122
                value_123._cell(4).value = value_127
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_128 = None
                try:
                    value_130 = local_t2p_l122_6062ad4e09_0.get()
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130.get()
                    value_129 = value_131
                except PortableFault as value_132:
                    value_128 = value_132
                    value_129 = None
                value_133 = local_t2p_l124_90f030d837_8
                if value_128 is not None:
                    raise value_128
                value_129._cell(5).value = value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_134 = None
                try:
                    value_136 = local_t2p_l122_6062ad4e09_0.get()
                    if value_136 is None:
                        raise PortableFault(1, None)
                    value_137 = value_136.get()
                    value_135 = value_137
                except PortableFault as value_138:
                    value_134 = value_138
                    value_135 = None
                value_139 = local_t2p_l125_dfc203f750_12
                if value_134 is not None:
                    raise value_134
                value_135._cell(6).value = value_139
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_140 = local_t2p_l131_8161343142_111
                _roots.operands[0].append(value_140)
                return value_140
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

def fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_charAt_34919____f622439dee"
    with state._heap.frame(state, (local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l306_e215249c92_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l307_165bfd6498_1.get()
                value_7 = value_6
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_5.cells):
                    raise PortableFault(1, None)
                value_9 = value_5.cells[value_8].get()
                local_t2p_l309_1a90556cb8_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l308_3e54626ab3_2.get()
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l309_1a90556cb8_9
                    value_14 = value_13 >= 55296.0
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l309_1a90556cb8_9
                    value_17 = value_16 <= 56319.0
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l307_165bfd6498_1.get()
                    value_20 = value_19 + 1.0
                    value_21 = local_t2p_l306_e215249c92_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_20 < value_25
                    value_18 = value_26
                if value_18:
                    try:
                        value_27 = local_t2p_l306_e215249c92_0.get()
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = local_t2p_l307_165bfd6498_1.get()
                        value_30 = value_29 + 1.0
                        value_31 = value_30
                        if math.isnan(value_31):
                            value_31 = 0
                        elif math.isinf(value_31):
                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                        else:
                            value_31 = int(value_31)
                        value_32 = int(value_31) & ((1 << 64) - 1)
                        if value_32 < 0 or value_32 >= len(value_28.cells):
                            raise PortableFault(1, None)
                        value_33 = value_28.cells[value_32].get()
                        local_t2p_l310_3975a271aa_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l310_3975a271aa_33
                        value_36 = value_35 >= 56320.0
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l310_3975a271aa_33
                            value_39 = value_38 <= 57343.0
                            value_37 = value_39
                        if value_37:
                            try:
                                value_40 = local_t2p_l309_1a90556cb8_9
                                value_41 = value_40 - 55296.0
                                value_42 = value_41 * 1024.0
                                value_43 = local_t2p_l310_3975a271aa_33
                                value_44 = value_43 - 56320.0
                                value_45 = value_42 + value_44
                                value_46 = value_45 + 65536.0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l309_1a90556cb8_9
                return value_47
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

def fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9"
    with state._heap.frame(state, (local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l322_de35ee4485_4 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l320_011cf9de93_2.get()
                local_t2p_l323_ed570822ba_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_8 = local_t2p_l322_de35ee4485_4
                        value_9 = local_t2p_l323_ed570822ba_6
                        value_10 = value_8 < value_9
                        value_11 = value_10
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_11:
                        break
                    try:
                        try:
                            value_12 = local_t2p_l322_de35ee4485_4
                            value_13 = local_t2p_l323_ed570822ba_6
                            value_14 = local_t2p_l322_de35ee4485_4
                            value_15 = value_13 - value_14
                            value_16 = local_t2p_l323_ed570822ba_6
                            value_17 = local_t2p_l322_de35ee4485_4
                            value_18 = value_16 - value_17
                            if 2.0 == 0.0:
                                value_19 = float('nan')
                            else:
                                try:
                                    value_19 = math.fmod(value_18, 2.0)
                                except ValueError:
                                    value_19 = float('nan')
                            value_20 = value_15 - value_19
                            if 2.0 == 0.0:
                                value_21 = float('nan') if value_20 == 0.0 or math.isnan(value_20) else math.copysign(float('inf'), value_20 * math.copysign(1.0, 2.0))
                            else:
                                value_21 = value_20 / 2.0
                            value_22 = value_12 + value_21
                            local_t2p_l324_b4cf9a5979_22 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l321_fbd27d887b_3.get()
                            value_25 = local_t2p_l318_9016ab678c_0.get()
                            _stmt_stack[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l319_55f9447d0a_1.get()
                            value_28 = value_27 + 3.0
                            value_29 = local_t2p_l324_b4cf9a5979_22
                            value_30 = 2.0 * value_29
                            value_31 = value_28 + value_30
                            value_32 = value_31
                            if math.isnan(value_32):
                                value_32 = 0
                            elif math.isinf(value_32):
                                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                            else:
                                value_32 = int(value_32)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            if value_33 < 0 or value_33 >= len(value_26.cells):
                                raise PortableFault(1, None)
                            value_34 = value_26.cells[value_33].get()
                            value_35 = value_24 < value_34
                            if value_35:
                                try:
                                    value_36 = local_t2p_l324_b4cf9a5979_22
                                    local_t2p_l323_ed570822ba_6 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l321_fbd27d887b_3.get()
                                    value_38 = local_t2p_l318_9016ab678c_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l319_55f9447d0a_1.get()
                                    value_41 = value_40 + 4.0
                                    value_42 = local_t2p_l324_b4cf9a5979_22
                                    value_43 = 2.0 * value_42
                                    value_44 = value_41 + value_43
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_39.cells[value_46].get()
                                    value_48 = value_37 > value_47
                                    if value_48:
                                        def value_49():
                                            nonlocal local_t2p_l322_de35ee4485_4, local_t2p_l323_ed570822ba_6, local_t2p_l324_b4cf9a5979_22
                                            try:
                                                value_50 = local_t2p_l324_b4cf9a5979_22
                                                value_51 = value_50 + 1.0
                                                local_t2p_l322_de35ee4485_4 = value_51
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_49()
                                    else:
                                        def value_52():
                                            nonlocal local_t2p_l322_de35ee4485_4, local_t2p_l323_ed570822ba_6, local_t2p_l324_b4cf9a5979_22
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_52()
                                except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_regexp_ts_flagsOf_45616____867556743c(state, local_t2p_l405_1e5446f27f_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_flagsOf_45616____867556743c"
    with state._heap.frame(state, (local_t2p_l405_1e5446f27f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l405_1e5446f27f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l405_1e5446f27f_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l406_d8306e591d_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l406_d8306e591d_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l406_d8306e591d_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 22
                            if value_13:
                                try:
                                    value_14 = local_t2p_l406_d8306e591d_9
                                    if value_14.tag != 22:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.cells[1].get()
                                    return value_15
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
            try:
                return ""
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

def fn_t2p_rt_regexp_ts_canonicalFlags_47021____5688535392(state, local_t2p_l424_7b20a309d4_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_canonicalFlags_47021____5688535392"
    with state._heap.frame(state, (local_t2p_l424_7b20a309d4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l425_ecf64a3b95_1 = "dgimsuvy"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l424_7b20a309d4_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l426_7af04a8f4d_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l426_7af04a8f4d_6)
                    value_9 = value_8
                local_t2p_l427_7597dba74e_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l425_ecf64a3b95_1
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l428_bb839307d8_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l428_bb839307d8_14)
                    value_17 = value_16
                local_t2p_l429_566fb868c4_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l430_688a88d892_18 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l431_a3c7a6ae7b_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l431_a3c7a6ae7b_19
                            value_22 = local_t2p_l429_566fb868c4_17.get()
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l432_a407c87dff_28 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l432_a407c87dff_28
                                            value_31 = local_t2p_l427_7597dba74e_9.get()
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_33 = len(value_32.cells)
                                            value_34 = int(value_33) & ((1 << 64) - 1)
                                            value_35 = float(value_34)
                                            value_36 = value_30 < value_35
                                            value_37 = value_36
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_37:
                                            break
                                        try:
                                            def value_38():
                                                nonlocal local_t2p_l425_ecf64a3b95_1, local_t2p_l430_688a88d892_18, local_t2p_l431_a3c7a6ae7b_19, local_t2p_l432_a407c87dff_28
                                                with _roots.heap.statement_context:
                                                    value_39 = local_t2p_l427_7597dba74e_9.get()
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l432_a407c87dff_28
                                                    value_42 = value_41
                                                    if math.isnan(value_42):
                                                        value_42 = 0
                                                    elif math.isinf(value_42):
                                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                                    else:
                                                        value_42 = int(value_42)
                                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                                    if value_43 < 0 or value_43 >= len(value_40.cells):
                                                        raise PortableFault(1, None)
                                                    value_44 = value_40.cells[value_43].get()
                                                    value_45 = local_t2p_l429_566fb868c4_17.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = local_t2p_l431_a3c7a6ae7b_19
                                                    value_48 = value_47
                                                    if math.isnan(value_48):
                                                        value_48 = 0
                                                    elif math.isinf(value_48):
                                                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                                    else:
                                                        value_48 = int(value_48)
                                                    value_49 = int(value_48) & ((1 << 64) - 1)
                                                    if value_49 < 0 or value_49 >= len(value_46.cells):
                                                        raise PortableFault(1, None)
                                                    value_50 = value_46.cells[value_49].get()
                                                    value_51 = value_44 == value_50
                                                    if value_51:
                                                        with _roots.heap.statement_context:
                                                            value_52 = local_t2p_l430_688a88d892_18
                                                            value_53 = local_t2p_l429_566fb868c4_17.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            if value_53 is None:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53.get()
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = local_t2p_l431_a3c7a6ae7b_19
                                                            value_56 = value_55
                                                            if math.isnan(value_56):
                                                                value_56 = 0
                                                            elif math.isinf(value_56):
                                                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                                            else:
                                                                value_56 = int(value_56)
                                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                                            value_58 = local_t2p_l431_a3c7a6ae7b_19
                                                            value_59 = value_58 + 1.0
                                                            value_60 = value_59
                                                            if math.isnan(value_60):
                                                                value_60 = 0
                                                            elif math.isinf(value_60):
                                                                value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                                            else:
                                                                value_60 = int(value_60)
                                                            value_61 = int(value_60) & ((1 << 64) - 1)
                                                            if value_57 < 0 or value_61 < value_57 or value_61 > len(value_54.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_62 = _roots.keep(bytearray())
                                                            for value_63 in range(value_57, value_61):
                                                                value_64 = _roots.keep(value_54.cells[value_63].get())
                                                                if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_65 = int(value_64)
                                                                value_62.append(value_65 & 255)
                                                                value_62.append(value_65 >> 8)
                                                            try:
                                                                value_66 = value_62.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_67 = value_52 + value_66
                                                            local_t2p_l430_688a88d892_18 = value_67
                                                    else:
                                                        pass
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_68():
                                                nonlocal local_t2p_l425_ecf64a3b95_1, local_t2p_l430_688a88d892_18, local_t2p_l431_a3c7a6ae7b_19, local_t2p_l432_a407c87dff_28
                                                try:
                                                    value_69 = local_t2p_l432_a407c87dff_28
                                                    value_70 = value_69 + 1.0
                                                    local_t2p_l432_a407c87dff_28 = value_70
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_68()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_71 = local_t2p_l431_a3c7a6ae7b_19
                                value_72 = value_71 + 1.0
                                local_t2p_l431_a3c7a6ae7b_19 = value_72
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
                value_73 = local_t2p_l430_688a88d892_18
                return value_73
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

_linked_fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa = False
def fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3):
    "Generated function: fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa"
    global _linked_fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa, unit_232313f05355, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa = True
    with state._heap.frame(state, (local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l456_b9221b7e47_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l456_b9221b7e47_5)
                    value_8 = value_7
                local_t2p_l457_5c93c63624_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l458_738c2d6f83_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l458_738c2d6f83_9
                            value_12 = value_11 * 2.0
                            value_13 = local_t2p_l455_0676711305_3.get()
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
                                value_20 = local_t2p_l455_0676711305_3.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l458_738c2d6f83_9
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
                                    value_29 = local_t2p_l455_0676711305_3.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l458_738c2d6f83_9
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
                                        value_38 = local_t2p_l457_5c93c63624_8.get()
                                        _stmt_stack[-1].append(value_38)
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
                                        value_43 = local_t2p_l457_5c93c63624_8.get()
                                        _stmt_stack[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l453_89415d9cf4_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l455_0676711305_3.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l458_738c2d6f83_9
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
                                        value_55 = local_t2p_l455_0676711305_3.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l458_738c2d6f83_9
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
                                        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb(state, value_46, value_54, value_63)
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
                                value_67 = local_t2p_l458_738c2d6f83_9
                                value_68 = value_67 + 1.0
                                local_t2p_l458_738c2d6f83_9 = value_68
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
                value_69 = local_t2p_l457_5c93c63624_8.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l459_f025a8fe43_71 = value_71
                _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l459_f025a8fe43_71
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("index")
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l455_0676711305_3.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = 0.0
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_80 = value_77.cells[value_79].get()
                value_81 = value_80
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_81,))
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l459_f025a8fe43_71
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("input")
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l454_5c168e2a85_2.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_89)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l460_9b507ad7c4_90 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l461_2459c399db_91 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_93 = local_t2p_l461_2459c399db_91
                            value_94 = local_t2p_l452_bb5b1c697e_0.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_96 = (value_95._fields[5].get() if value_95._addressed & (1 << 5) else value_95._fields[5])
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = len(value_97.cells)
                            value_99 = int(value_98) & ((1 << 64) - 1)
                            value_100 = float(value_99)
                            value_101 = value_93 < value_100
                            value_102 = value_101
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_102:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_103 = local_t2p_l452_bb5b1c697e_0.get()
                                _stmt_stack[-1].append(value_103)
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = (value_104._fields[5].get() if value_104._addressed & (1 << 5) else value_104._fields[5])
                                _stmt_stack[-1].append(value_105)
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l461_2459c399db_91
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
                                value_111 = value_110 != ""
                                if value_111:
                                    try:
                                        local_t2p_l460_9b507ad7c4_90 = True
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
                                value_112 = local_t2p_l461_2459c399db_91
                                value_113 = value_112 + 1.0
                                local_t2p_l461_2459c399db_91 = value_113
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
            with _roots.heap.statement_context:
                value_114 = local_t2p_l460_9b507ad7c4_90
                if value_114:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_116, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = value_119
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_120,))
                            _stmt_stack[-1].append(value_121)
                            local_t2p_l462_8dbc4a143e_121 = _roots.bind(_Cell(value_121))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l463_04970c883d_122 = 1.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_124 = local_t2p_l463_04970c883d_122
                                        value_125 = local_t2p_l452_bb5b1c697e_0.get()
                                        if value_125 is None:
                                            raise PortableFault(1, None)
                                        value_126 = value_125.get()
                                        value_127 = (value_126._fields[5].get() if value_126._addressed & (1 << 5) else value_126._fields[5])
                                        if value_127 is None:
                                            raise PortableFault(1, None)
                                        value_128 = value_127.get()
                                        value_129 = len(value_128.cells)
                                        value_130 = int(value_129) & ((1 << 64) - 1)
                                        value_131 = float(value_130)
                                        value_132 = value_124 < value_131
                                        value_133 = value_132
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_133:
                                        break
                                    try:
                                        def value_134():
                                            nonlocal local_t2p_l460_9b507ad7c4_90, local_t2p_l463_04970c883d_122
                                            with _roots.heap.statement_context:
                                                value_135 = local_t2p_l452_bb5b1c697e_0.get()
                                                _stmt_stack[-1].append(value_135)
                                                if value_135 is None:
                                                    raise PortableFault(1, None)
                                                value_136 = value_135.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = (value_136._fields[5].get() if value_136._addressed & (1 << 5) else value_136._fields[5])
                                                _stmt_stack[-1].append(value_137)
                                                if value_137 is None:
                                                    raise PortableFault(1, None)
                                                value_138 = value_137.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = local_t2p_l463_04970c883d_122
                                                value_140 = value_139
                                                if math.isnan(value_140):
                                                    value_140 = 0
                                                elif math.isinf(value_140):
                                                    value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                                else:
                                                    value_140 = int(value_140)
                                                value_141 = int(value_140) & ((1 << 64) - 1)
                                                if value_141 < 0 or value_141 >= len(value_138.cells):
                                                    raise PortableFault(1, None)
                                                value_142 = value_138.cells[value_141].get()
                                                value_143 = value_142 != ""
                                                if value_143:
                                                    with _roots.heap.statement_context:
                                                        value_144 = local_t2p_l462_8dbc4a143e_121.get()
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = local_t2p_l452_bb5b1c697e_0.get()
                                                        _stmt_stack[-1].append(value_146)
                                                        if value_146 is None:
                                                            raise PortableFault(1, None)
                                                        value_147 = value_146.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = (value_147._fields[5].get() if value_147._addressed & (1 << 5) else value_147._fields[5])
                                                        _stmt_stack[-1].append(value_148)
                                                        if value_148 is None:
                                                            raise PortableFault(1, None)
                                                        value_149 = value_148.get()
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = local_t2p_l463_04970c883d_122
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
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = local_t2p_l457_5c93c63624_8.get()
                                                        _stmt_stack[-1].append(value_155)
                                                        if value_155 is None:
                                                            raise PortableFault(1, None)
                                                        value_156 = value_155.get()
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l463_04970c883d_122
                                                        value_158 = value_157
                                                        if math.isnan(value_158):
                                                            value_158 = 0
                                                        elif math.isinf(value_158):
                                                            value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                                                        else:
                                                            value_158 = int(value_158)
                                                        value_159 = int(value_158) & ((1 << 64) - 1)
                                                        if value_159 < 0 or value_159 >= len(value_156.cells):
                                                            raise PortableFault(1, None)
                                                        value_160 = value_156.cells[value_159].get()
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = _Cell(value_160)
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_145, value_154, value_161)
                                                else:
                                                    pass
                                        value_134()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_163():
                                            nonlocal local_t2p_l460_9b507ad7c4_90, local_t2p_l463_04970c883d_122
                                            try:
                                                value_164 = local_t2p_l463_04970c883d_122
                                                value_165 = value_164 + 1.0
                                                local_t2p_l463_04970c883d_122 = value_165
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_163()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_166 = local_t2p_l459_f025a8fe43_71
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell("groups")
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l462_8dbc4a143e_121.get()
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_167, value_168, value_170)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_172 = local_t2p_l459_f025a8fe43_71
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell("groups")
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_173, value_174, value_176)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_178 = local_t2p_l459_f025a8fe43_71
                _roots.operands[0].append(value_178)
                return value_178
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

_linked_fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8 = False
def fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8(state, local_t2p_l495_67f356c5ec_0):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8"
    global _linked_fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8, unit_4d89f1d7a209, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8 = True
    with state._heap.frame(state, (local_t2p_l495_67f356c5ec_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l495_67f356c5ec_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_efc399a19347.fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb(state, value_3, value_5)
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

_linked_fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516 = False
def fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516(state, local_t2p_l618_d76d2823e2_0, local_t2p_l619_1075a75d17_1):
    "Generated function: fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516"
    global _linked_fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516, unit_4f482208d373, unit_851cbb19034b, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516 = True
    with state._heap.frame(state, (local_t2p_l618_d76d2823e2_0, local_t2p_l619_1075a75d17_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l618_d76d2823e2_0.get()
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
                    value_10 = local_t2p_l618_d76d2823e2_0.get()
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
                    value_9 = value_14
                else:
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                local_t2p_l620_e3a4465859_15 = value_9
                _roots.scopes[-1].append(local_t2p_l620_e3a4465859_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l618_d76d2823e2_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_21 > 1.0
                if value_22:
                    value_24 = local_t2p_l618_d76d2823e2_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 1.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    _stmt_stack[-1].append(value_28)
                    value_23 = value_28
                else:
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_23 = value_29
                local_t2p_l621_978a7447ec_29 = value_23
                _roots.scopes[-1].append(local_t2p_l621_978a7447ec_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l620_e3a4465859_15
                value_32 = value_31.tag
                value_33 = value_32 == 7
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l620_e3a4465859_15
                    if value_35.tag != 7:
                        raise PortableFault(1, None)
                    value_36 = value_35._read(0)
                    _stmt_stack[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                    _stmt_stack[-1].append(value_38)
                    value_39 = _storage._read_tag_1ace6f09ebc9cd(value_38, _roots.operands[-1])
                    value_40 = value_39 == 22
                    value_34 = value_40
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l620_e3a4465859_15
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l621_978a7447ec_29
                        value_46 = value_45.tag
                        value_47 = value_46 == 0
                        if value_47:
                            value_49 = local_t2p_l620_e3a4465859_15
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = fn_t2p_rt_regexp_ts_flagsOf_45616____867556743c(state, value_50)
                            value_48 = value_51
                        else:
                            value_52 = local_t2p_l621_978a7447ec_29
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_53)
                            value_48 = value_54
                        value_55 = _Cell(value_48)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_4f482208d373.fn_t2p_rt_regexp_ts_newPattern_46226____868b7e0653(state, value_44, value_55)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l619_1075a75d17_1.get()
                if value_57:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l620_e3a4465859_15
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell("source")
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                            _stmt_stack[-1].append(value_61)
                            local_t2p_l622_45ac3b43a3_61 = value_61
                            _roots.scopes[-1].append(local_t2p_l622_45ac3b43a3_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l621_978a7447ec_29
                            value_64 = value_63.tag
                            value_65 = value_64 == 0
                            if value_65:
                                value_67 = local_t2p_l620_e3a4465859_15
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("flags")
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                _stmt_stack[-1].append(value_70)
                                value_66 = value_70
                            else:
                                value_71 = local_t2p_l621_978a7447ec_29
                                value_66 = value_71
                            local_t2p_l623_9ee99d117b_71 = value_66
                            _roots.scopes[-1].append(local_t2p_l623_9ee99d117b_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l622_45ac3b43a3_61
                            value_74 = value_73.tag
                            value_75 = value_74 == 0
                            if value_75:
                                value_77 = ""
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                _stmt_stack[-1].append(value_78)
                                state._heap.poll()
                                value_76 = value_78
                            else:
                                value_79 = local_t2p_l622_45ac3b43a3_61
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_80)
                                _stmt_stack[-1].append(value_81)
                                value_76 = value_81
                            value_82 = _Cell(value_76)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l623_9ee99d117b_71
                            value_84 = value_83.tag
                            value_85 = value_84 == 0
                            if value_85:
                                value_86 = ""
                            else:
                                value_87 = local_t2p_l623_9ee99d117b_71
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_88)
                                value_86 = value_89
                            value_90 = _Cell(value_86)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_4f482208d373.fn_t2p_rt_regexp_ts_newPattern_46226____868b7e0653(state, value_82, value_90)
                            _stmt_stack[-1].append(value_91)
                            _roots.operands[0].append(value_91)
                            return value_91
                        except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l620_e3a4465859_15
                value_93 = value_92.tag
                value_94 = value_93 == 0
                if value_94:
                    value_96 = ""
                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                    _stmt_stack[-1].append(value_97)
                    state._heap.poll()
                    value_95 = value_97
                else:
                    value_98 = local_t2p_l620_e3a4465859_15
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_99)
                    _stmt_stack[-1].append(value_100)
                    value_95 = value_100
                value_101 = _Cell(value_95)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l621_978a7447ec_29
                value_103 = value_102.tag
                value_104 = value_103 == 0
                if value_104:
                    value_105 = ""
                else:
                    value_106 = local_t2p_l621_978a7447ec_29
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_107)
                    value_105 = value_108
                value_109 = _Cell(value_105)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_4f482208d373.fn_t2p_rt_regexp_ts_newPattern_46226____868b7e0653(state, value_101, value_109)
                _stmt_stack[-1].append(value_110)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6 = False
def fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6, unit_232313f05355, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("RegExp.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
