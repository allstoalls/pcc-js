# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_isSyntaxChar_4327____7a01753c54(state, local_t2p_l22_ac72df1520_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isSyntaxChar_4327____7a01753c54"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l22_ac72df1520_0.get()
            value_3 = value_2 == 94.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l22_ac72df1520_0.get()
                value_6 = value_5 == 36.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l22_ac72df1520_0.get()
                value_9 = value_8 == 92.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l22_ac72df1520_0.get()
                value_12 = value_11 == 46.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l22_ac72df1520_0.get()
                value_15 = value_14 == 42.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l22_ac72df1520_0.get()
                value_18 = value_17 == 43.0
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l22_ac72df1520_0.get()
                value_21 = value_20 == 63.0
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l22_ac72df1520_0.get()
                value_24 = value_23 == 40.0
                value_22 = value_24
            value_25 = value_22
            if not value_22:
                value_26 = local_t2p_l22_ac72df1520_0.get()
                value_27 = value_26 == 41.0
                value_25 = value_27
            value_28 = value_25
            if not value_25:
                value_29 = local_t2p_l22_ac72df1520_0.get()
                value_30 = value_29 == 91.0
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l22_ac72df1520_0.get()
                value_33 = value_32 == 93.0
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l22_ac72df1520_0.get()
                value_36 = value_35 == 123.0
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l22_ac72df1520_0.get()
                value_39 = value_38 == 125.0
                value_37 = value_39
            value_40 = value_37
            if not value_37:
                value_41 = local_t2p_l22_ac72df1520_0.get()
                value_42 = value_41 == 124.0
                value_40 = value_42
            value_43 = value_40
            if not value_40:
                value_44 = local_t2p_l22_ac72df1520_0.get()
                value_45 = value_44 == 47.0
                value_43 = value_45
            _leaf_result = value_43
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l22_ac72df1520_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_regExpTest_50773____5d27f62282 = False
def fn_t2p_rt_regexp_ts_regExpTest_50773____5d27f62282(state, local_t2p_l472_0e053d156a_0, local_t2p_l473_c953517ffb_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpTest_50773____5d27f62282"
    global _linked_fn_t2p_rt_regexp_ts_regExpTest_50773____5d27f62282, unit_232313f05355, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_regExpTest_50773____5d27f62282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_regExpTest_50773____5d27f62282 = True
    with state._heap.frame(state, (local_t2p_l472_0e053d156a_0, local_t2p_l473_c953517ffb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l472_0e053d156a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l472_0e053d156a_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_efc399a19347.fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660(state, value_7)
                        value_9 = value_8 + ""
                        value_10 = "Method RegExp.prototype.test called on incompatible receiver " + value_9
                        value_11 = _Cell(value_10)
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
                value_13 = local_t2p_l473_c953517ffb_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l474_1c07885d0b_18 = value_18
                _roots.scopes[-1].append(local_t2p_l474_1c07885d0b_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l472_0e053d156a_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("exec")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l475_7e914a0058_23 = value_23
                _roots.scopes[-1].append(local_t2p_l475_7e914a0058_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l475_7e914a0058_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_26)
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l475_7e914a0058_23
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2(state, value_30)
                    value_32 = not (value_31)
                    value_28 = value_32
                if value_28:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l475_7e914a0058_23
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l472_0e053d156a_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = local_t2p_l474_1c07885d0b_18
                                    value_38 = _Cell(value_37)
                                    value_39 = _Vector([value_38], 1)
                                    local_t2p_l476_ffeb3cef7b_39 = _roots.bind(_Cell(value_39))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = _roots.keep(local_t2p_l476_ffeb3cef7b_39)
                                value_42 = value_41
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_34, value_36, value_43)
                            _stmt_stack[-1].append(value_44)
                            local_t2p_l477_c38470c0d3_44 = value_44
                            _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l477_c38470c0d3_44
                            value_47 = value_46.tag
                            value_48 = value_47 != 7
                            value_49 = value_48
                            if value_48:
                                value_50 = local_t2p_l477_c38470c0d3_44
                                value_51 = value_50.tag
                                value_52 = value_51 != 1
                                value_49 = value_52
                            if value_49:
                                _stmt_stack.append([])
                                try:
                                    value_53 = _Cell("RegExp exec method returned something other than an Object or null")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_53)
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
                            value_55 = local_t2p_l477_c38470c0d3_44
                            value_56 = value_55.tag
                            value_57 = value_56 != 1
                            value_58 = value_57
                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                            _roots.operands[0].append(value_59)
                            return value_59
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
                value_60 = local_t2p_l472_0e053d156a_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l474_1c07885d0b_18
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_efc399a19347.fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90(state, value_61, value_65)
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = len(value_67.cells)
                value_69 = int(value_68) & ((1 << 64) - 1)
                value_70 = float(value_69)
                value_71 = value_70 > 0.0
                value_72 = value_71
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                _stmt_stack[-1].append(value_73)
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577 = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577(state, local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577, unit_232313f05355, unit_4d89f1d7a209, unit_5a6dc32cde16, unit_ac73ed8aef22, unit_ba81cffc06f1, unit_d79bc5f7d0bd, unit_de618a50001c, unit_efc399a19347, unit_f3e69b8f1871, unit_f5a25cf338b8, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577 = True
    with state._heap.frame(state, (local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l508_c00033ee7a_1.get()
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
                    value_10 = local_t2p_l508_c00033ee7a_1.get()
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
                value_16 = _Cell(value_9)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_16)
                local_t2p_l509_30ff9f5cf5_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l507_974132fc1e_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l510_f728cb540b_21 = value_21
                _roots.scopes[-1].append(local_t2p_l510_f728cb540b_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l507_974132fc1e_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("flags")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_27)
                local_t2p_l511_fda375da5f_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l510_f728cb540b_21
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l507_974132fc1e_0.get()
                        value_33 = _Cell(value_32)
                        value_34 = local_t2p_l511_fda375da5f_28
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        value_37 = _Cell(value_36)
                        value_38 = _Vector([value_33, value_37], 2)
                        local_t2p_l512_06d1e42187_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l512_06d1e42187_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_31, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l513_e75f8ec5d5_43 = value_43
                _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l513_e75f8ec5d5_43
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l507_974132fc1e_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_46, value_47, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l513_e75f8ec5d5_43
                        value_59 = local_t2p_l509_30ff9f5cf5_17
                        value_60 = local_t2p_l511_fda375da5f_28
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(103.0)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, value_61, value_62)
                        value_64 = local_t2p_l511_fda375da5f_28
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(117.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, value_65, value_66)
                        value_68 = value_67
                        if not value_67:
                            value_69 = local_t2p_l511_fda375da5f_28
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(118.0)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, value_70, value_71)
                            value_68 = value_72
                        value_73 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_53224___7f8e547b8c(value_58, value_59, value_63, value_68, False, False))
                        local_t2p_l514_a1b60fd3d9_73 = _roots.bind(_Cell(value_73))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l514_a1b60fd3d9_73)
                    value_76 = value_75
                local_t2p_l515_5a7553e71f_76 = value_76
                _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l515_5a7553e71f_76
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                def value_80(capture0):
                    def invoke(argument1, argument2):
                        return unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_81 = capture0.get()
                        value_82 = _Cell(value_81)
                        return value_80(value_82)
                    return _Function(unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df, invoke, clone, state._function_code(unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df), (state, capture0,))
                value_83 = _roots.keep(value_80(value_79))
                local_t2p_l516_ae30b01bc5_83 = value_83
                _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b.get()
                _stmt_stack[-1].append(value_85)
                value_86 = value_85
                _stmt_stack[-1].append(value_86)
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l516_ae30b01bc5_83
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(24, [value_90])
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_88, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = value_93
                _stmt_stack[-1].append(value_94)
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_94,))
                _stmt_stack[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5 = False
def fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5, unit_232313f05355, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("RegExpStringIterator.prototype")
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

_linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1712__13b95cfa2f = False
def fn_t2p_rt_regexp_ts_regExpGlobalCache_1712__13b95cfa2f(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpGlobalCache_1712__13b95cfa2f"
    global _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1712__13b95cfa2f, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1712__13b95cfa2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1712__13b95cfa2f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3 = False
def fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326 = False
def fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a(state)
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
