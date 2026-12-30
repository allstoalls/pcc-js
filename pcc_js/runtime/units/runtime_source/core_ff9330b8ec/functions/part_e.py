# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b = False
def fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state):
    "Generated function: fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b"
    global _linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d"
    with state._heap.frame(state, (local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l983_a39571ced0_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                value_6 = _storage._copy_bd2038ed2e069f(value_5, False)
                local_t2p_l985_b7ab385b8e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l985_b7ab385b8e_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l984_4cbc439eff_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                value_11 = value_10 != ""
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l985_b7ab385b8e_6
                    value_14 = _storage._read_tag_bd2038ed2e069f(value_13, _roots.operands[-1])
                    value_15 = value_14 == 14
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l985_b7ab385b8e_6
                        if value_16.tag != 14:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l984_4cbc439eff_1.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_22 = value_17.invoke(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l984_4cbc439eff_1.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[8].get() if value_24._addressed & (1 << 8) else value_24._fields[8])
                value_26 = value_25 != ""
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l985_b7ab385b8e_6
                    value_29 = _storage._read_tag_bd2038ed2e069f(value_28, _roots.operands[-1])
                    value_30 = value_29 == 35
                    value_27 = value_30
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l985_b7ab385b8e_6
                        if value_31.tag != 35:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l984_4cbc439eff_1.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                        _stmt_stack[-1].append(value_35)
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_37 = value_32.invoke(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4 = False
def fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, local_t2p_l1099_8ad209721c_0, local_t2p_l1100_f951e1fb31_1, local_t2p_l1101_34f40f1705_2, local_t2p_l1102_f3c56e2d52_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4"
    global _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4 = True
    with state._heap.frame(state, (local_t2p_l1099_8ad209721c_0, local_t2p_l1100_f951e1fb31_1, local_t2p_l1101_34f40f1705_2, local_t2p_l1102_f3c56e2d52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1099_8ad209721c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1102_f3c56e2d52_3.get()
                        value_9 = not (value_8)
                        value_10 = value_9
                        if value_9:
                            value_11 = local_t2p_l1099_8ad209721c_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                            value_13 = value_12 != 0
                            value_10 = value_13
                        value_14 = value_10
                        if value_10:
                            value_15 = local_t2p_l1099_8ad209721c_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                            value_17 = value_16 != 1
                            value_14 = value_17
                        if value_14:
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
                        value_18 = local_t2p_l1099_8ad209721c_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                        value_20 = value_19 == 0
                        value_21 = value_20
                        if not value_20:
                            value_22 = local_t2p_l1099_8ad209721c_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                            value_24 = value_23 == 1
                            value_21 = value_24
                        if value_21:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1099_8ad209721c_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l1100_f951e1fb31_1.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _storage._copy_722c8d56560652(value_28, False)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(False)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, value_27, value_30, value_31)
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
                        value_33 = local_t2p_l1099_8ad209721c_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_35)
                        value_37 = "Cannot set properties of " + value_36
                        value_38 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_40)
                        value_42 = value_41 + "')"
                        value_43 = " (setting '" + value_42
                        value_44 = value_37 + value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_45)
                        _stmt_stack[-1].append(value_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l1099_8ad209721c_0.get()
                if value_47.tag != 7:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                value_51 = _storage._copy_bd2038ed2e069f(value_50, False)
                local_t2p_l1103_a74c1398dc_51 = _roots.bind(_Cell(value_51))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l1103_a74c1398dc_51.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._read_tag_bd2038ed2e069f(value_53, _roots.operands[-1])
                value_55 = value_54 == 1
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1099_8ad209721c_0.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _storage._copy_722c8d56560652(value_59, False)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l1101_34f40f1705_2.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l1099_8ad209721c_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l1102_f3c56e2d52_3.get()
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_58, value_61, value_64, value_67, value_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l1103_a74c1398dc_51.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _storage._read_tag_bd2038ed2e069f(value_71, _roots.operands[-1])
                value_73 = value_72 == 36
                value_74 = value_73
                if value_73:
                    value_75 = local_t2p_l1100_f951e1fb31_1.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = _storage._read_tag_722c8d56560652(value_75, _roots.operands[-1])
                    value_77 = value_76 == 4
                    value_74 = value_77
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_78)
                        if value_78.tag != 4:
                            raise PortableFault(1, None)
                        value_79 = value_78._read(0)
                        value_80 = "Failed to set a named property '" + value_79
                        value_81 = value_80 + "' on 'WindowProperties': Named property setter is not supported."
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_82)
                        _stmt_stack[-1].append(value_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l1103_a74c1398dc_51.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _storage._read_tag_bd2038ed2e069f(value_84, _roots.operands[-1])
                value_86 = value_85 == 16
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l1103_a74c1398dc_51.get()
                        _stmt_stack[-1].append(value_87)
                        if value_87.tag != 16:
                            raise PortableFault(1, None)
                        value_88 = value_87._read(1)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l1101_34f40f1705_2.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _storage._copy_722c8d56560652(value_91, False)
                        _stmt_stack[-1].append(value_92)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_93 = value_88.invoke(value_90, value_92)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l1103_a74c1398dc_51.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _storage._read_tag_bd2038ed2e069f(value_94, _roots.operands[-1])
                value_96 = value_95 == 33
                if value_96:
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l1103_a74c1398dc_51.get()
                        _stmt_stack[-1].append(value_97)
                        if value_97.tag != 33:
                            raise PortableFault(1, None)
                        value_98 = value_97._read(0)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _storage._copy_722c8d56560652(value_100, False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_99, value_102)
                        local_t2p_l1104_b2e9ccb814_103 = value_103
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l1104_b2e9ccb814_103
                        value_106 = -(2.0)
                        value_107 = value_105 != value_106
                        if value_107:
                            _stmt_stack.append([])
                            try:
                                value_108 = local_t2p_l1103_a74c1398dc_51.get()
                                _stmt_stack[-1].append(value_108)
                                if value_108.tag != 33:
                                    raise PortableFault(1, None)
                                value_109 = value_108._read(0)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l1104_b2e9ccb814_103
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l1101_34f40f1705_2.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _storage._copy_722c8d56560652(value_113, False)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_73e301235121.fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40(state, value_110, value_112, value_115)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_117 = local_t2p_l1103_a74c1398dc_51.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _storage._read_tag_bd2038ed2e069f(value_117, _roots.operands[-1])
                value_119 = value_118 == 30
                value_120 = value_119
                if value_119:
                    value_121 = local_t2p_l1100_f951e1fb31_1.get()
                    _stmt_stack[-1].append(value_121)
                    value_122 = _storage._read_tag_722c8d56560652(value_121, _roots.operands[-1])
                    value_123 = value_122 == 4
                    value_120 = value_123
                if value_120:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l1102_f3c56e2d52_3.get()
                        value_125 = not (value_124)
                        if value_125:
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
                        value_126 = local_t2p_l1103_a74c1398dc_51.get()
                        _stmt_stack[-1].append(value_126)
                        if value_126.tag != 30:
                            raise PortableFault(1, None)
                        value_127 = value_126._read(1)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_129)
                        if value_129.tag != 4:
                            raise PortableFault(1, None)
                        value_130 = value_129._read(0)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_128, value_131)
                        value_133 = value_132 < 0.0
                        if value_133:
                            _stmt_stack.append([])
                            try:
                                value_134 = local_t2p_l1100_f951e1fb31_1.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = _storage._copy_722c8d56560652(value_134, False)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_136)
                                value_138 = value_137 + ", object is not extensible"
                                value_139 = "Cannot add property " + value_138
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_140)
                                _stmt_stack[-1].append(value_141)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_142 = local_t2p_l1100_f951e1fb31_1.get()
                                _stmt_stack[-1].append(value_142)
                                value_143 = _storage._copy_722c8d56560652(value_142, False)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_144)
                                value_146 = value_145 + "' of object '[object Module]'"
                                value_147 = "Cannot assign to read only property '" + value_146
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_148)
                                _stmt_stack[-1].append(value_149)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l1103_a74c1398dc_51.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _storage._read_tag_bd2038ed2e069f(value_150, _roots.operands[-1])
                value_152 = value_151 == 3
                value_153 = value_152
                if value_152:
                    value_154 = local_t2p_l1100_f951e1fb31_1.get()
                    _stmt_stack[-1].append(value_154)
                    value_155 = _storage._read_tag_722c8d56560652(value_154, _roots.operands[-1])
                    value_156 = value_155 == 4
                    value_153 = value_156
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l1100_f951e1fb31_1.get()
                        _stmt_stack[-1].append(value_157)
                        if value_157.tag != 4:
                            raise PortableFault(1, None)
                        value_158 = value_157._read(0)
                        value_159 = value_158 == "length"
                        if value_159:
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l1103_a74c1398dc_51.get()
                                _stmt_stack[-1].append(value_160)
                                if value_160.tag != 3:
                                    raise PortableFault(1, None)
                                value_161 = value_160._read(2)
                                _stmt_stack[-1].append(value_161)
                                if value_161 is None:
                                    raise PortableFault(1, None)
                                value_162 = value_161.get()
                                _stmt_stack[-1].append(value_162)
                                value_163 = (value_162._fields[4].get() if value_162._addressed & (1 << 4) else value_162._fields[4])
                                value_164 = not (value_163)
                                if value_164:
                                    with _roots.heap.statement_context:
                                        value_165 = local_t2p_l1102_f3c56e2d52_3.get()
                                        if value_165:
                                            def value_166():
                                                with _roots.heap.statement_context:
                                                    value_167 = _Cell("Cannot assign to read only property 'length' of object '[object Array]'")
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_167)
                                                    _stmt_stack[-1].append(value_168)
                                            value_166()
                                        else:
                                            pass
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
                                value_169 = local_t2p_l1099_8ad209721c_0.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _storage._copy_722c8d56560652(value_169, False)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = local_t2p_l1101_34f40f1705_2.get()
                                _stmt_stack[-1].append(value_172)
                                value_173 = _storage._copy_722c8d56560652(value_172, False)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l1102_f3c56e2d52_3.get()
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78(state, value_171, value_174, value_176)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_178 = local_t2p_l1099_8ad209721c_0.get()
                if value_178.tag != 7:
                    raise PortableFault(1, None)
                value_179 = value_178._read(0)
                local_t2p_l1105_9b84fb5548_179 = _roots.bind(_Cell(value_179))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_181 = local_t2p_l1103_a74c1398dc_51.get()
                value_182 = _storage._read_tag_bd2038ed2e069f(value_181, None)
                value_183 = value_182 == 0
                local_t2p_l1106_9c8d00aa3c_183 = value_183
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_185 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_185:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_186 = local_t2p_l1105_9b84fb5548_179.get()
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    value_188 = (value_187._fields[6].get() if value_187._addressed & (1 << 6) else value_187._fields[6])
                                    value_189 = _storage._copy_bd2038ed2e069f(value_188, False)
                                    local_t2p_l1107_9cec19b6df_189 = _roots.bind(_Cell(value_189))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l1107_9cec19b6df_189.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _storage._read_tag_bd2038ed2e069f(value_191, _roots.operands[-1])
                                    value_193 = value_192 != 0
                                    if value_193:
                                        def value_194():
                                            nonlocal local_t2p_l1106_9c8d00aa3c_183
                                            try:
                                                local_t2p_l1106_9c8d00aa3c_183 = False
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_194()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_195 = local_t2p_l1107_9cec19b6df_189.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _storage._read_tag_bd2038ed2e069f(value_195, _roots.operands[-1])
                                    value_197 = value_196 == 1
                                    if value_197:
                                        def value_198():
                                            nonlocal local_t2p_l1106_9c8d00aa3c_183
                                            _stmt_stack.append([])
                                            try:
                                                value_199 = local_t2p_l1105_9b84fb5548_179.get()
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = _Cell(value_199)
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_200)
                                                _stmt_stack[-1].append(value_201)
                                                value_202 = _Cell(value_201)
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = local_t2p_l1100_f951e1fb31_1.get()
                                                _stmt_stack[-1].append(value_203)
                                                value_204 = _storage._copy_722c8d56560652(value_203, False)
                                                _stmt_stack[-1].append(value_204)
                                                value_205 = _Cell(value_204)
                                                _stmt_stack[-1].append(value_205)
                                                value_206 = local_t2p_l1101_34f40f1705_2.get()
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = _storage._copy_722c8d56560652(value_206, False)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = _Cell(value_207)
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = local_t2p_l1099_8ad209721c_0.get()
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = _storage._copy_722c8d56560652(value_209, False)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = _Cell(value_210)
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = local_t2p_l1102_f3c56e2d52_3.get()
                                                value_213 = _Cell(value_212)
                                                _stmt_stack[-1].append(value_213)
                                                value_214 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_202, value_205, value_208, value_211, value_213)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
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
                                        value_198()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_215 = local_t2p_l1107_9cec19b6df_189.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _storage._read_tag_bd2038ed2e069f(value_215, _roots.operands[-1])
                                    value_217 = value_216 == 33
                                    value_218 = value_217
                                    if value_217:
                                        value_219 = local_t2p_l1105_9b84fb5548_179.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = local_t2p_l1099_8ad209721c_0.get()
                                        _stmt_stack[-1].append(value_220)
                                        if value_220.tag != 7:
                                            raise PortableFault(1, None)
                                        value_221 = value_220._read(0)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _reference_identity(value_219) != _reference_identity(value_221)
                                        value_218 = value_222
                                    value_223 = value_218
                                    if value_218:
                                        value_224 = local_t2p_l1107_9cec19b6df_189.get()
                                        _stmt_stack[-1].append(value_224)
                                        if value_224.tag != 33:
                                            raise PortableFault(1, None)
                                        value_225 = value_224._read(0)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = local_t2p_l1100_f951e1fb31_1.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _storage._copy_722c8d56560652(value_227, False)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_226, value_229)
                                        value_231 = -(2.0)
                                        value_232 = value_230 != value_231
                                        value_223 = value_232
                                    if value_223:
                                        def value_233():
                                            nonlocal local_t2p_l1106_9c8d00aa3c_183
                                            _stmt_stack.append([])
                                            try:
                                                value_234 = _Cell("t2p: assigning through an inherited byte view element is not translated yet")
                                                _stmt_stack[-1].append(value_234)
                                                value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_234)
                                                _stmt_stack[-1].append(value_235)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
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
                                        value_233()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_236 = local_t2p_l1107_9cec19b6df_189.get()
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _storage._read_tag_bd2038ed2e069f(value_236, _roots.operands[-1])
                                    value_238 = value_237 == 3
                                    value_239 = value_238
                                    if value_238:
                                        value_240 = local_t2p_l1100_f951e1fb31_1.get()
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _storage._read_tag_722c8d56560652(value_240, _roots.operands[-1])
                                        value_242 = value_241 == 4
                                        value_239 = value_242
                                    if value_239:
                                        def value_243():
                                            nonlocal local_t2p_l1106_9c8d00aa3c_183
                                            _stmt_stack.append([])
                                            try:
                                                value_244 = local_t2p_l1100_f951e1fb31_1.get()
                                                _stmt_stack[-1].append(value_244)
                                                if value_244.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_245 = value_244._read(0)
                                                value_246 = _Cell(value_245)
                                                _stmt_stack[-1].append(value_246)
                                                value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_246)
                                                local_t2p_l1108_afe448de57_247 = value_247
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_249 = local_t2p_l1100_f951e1fb31_1.get()
                                                _stmt_stack[-1].append(value_249)
                                                if value_249.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_250 = value_249._read(0)
                                                value_251 = value_250 == "length"
                                                value_252 = value_251
                                                if not value_251:
                                                    value_253 = local_t2p_l1108_afe448de57_247
                                                    value_254 = value_253 >= 0.0
                                                    value_255 = value_254
                                                    if value_254:
                                                        value_256 = local_t2p_l1108_afe448de57_247
                                                        value_257 = local_t2p_l1107_9cec19b6df_189.get()
                                                        _stmt_stack[-1].append(value_257)
                                                        if value_257.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_258 = value_257._read(0)
                                                        _stmt_stack[-1].append(value_258)
                                                        if value_258 is None:
                                                            raise PortableFault(1, None)
                                                        value_259 = value_258.get()
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = len(value_259.cells)
                                                        value_261 = int(value_260) & ((1 << 64) - 1)
                                                        value_262 = float(value_261)
                                                        value_263 = value_256 < value_262
                                                        value_255 = value_263
                                                    value_264 = value_255
                                                    if value_255:
                                                        value_265 = local_t2p_l1107_9cec19b6df_189.get()
                                                        _stmt_stack[-1].append(value_265)
                                                        if value_265.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_266 = value_265._read(1)
                                                        _stmt_stack[-1].append(value_266)
                                                        if value_266 is None:
                                                            raise PortableFault(1, None)
                                                        value_267 = value_266.get()
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = local_t2p_l1108_afe448de57_247
                                                        value_269 = value_268
                                                        if math.isnan(value_269):
                                                            value_269 = 0
                                                        elif math.isinf(value_269):
                                                            value_269 = ((1 << 64) - 1) if value_269 > 0 else 0
                                                        else:
                                                            value_269 = int(value_269)
                                                        value_270 = int(value_269) & ((1 << 64) - 1)
                                                        if value_270 < 0 or value_270 >= len(value_267.cells):
                                                            raise PortableFault(1, None)
                                                        value_271 = value_267.cells[value_270].get()
                                                        value_264 = value_271
                                                    value_252 = value_264
                                                if value_252:
                                                    with _roots.heap.statement_context:
                                                        value_272 = local_t2p_l1100_f951e1fb31_1.get()
                                                        _stmt_stack[-1].append(value_272)
                                                        if value_272.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_273 = value_272._read(0)
                                                        value_274 = value_273 == "length"
                                                        if value_274:
                                                            value_276 = local_t2p_l1107_9cec19b6df_189.get()
                                                            _stmt_stack[-1].append(value_276)
                                                            if value_276.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_277 = value_276._read(2)
                                                            _stmt_stack[-1].append(value_277)
                                                            if value_277 is None:
                                                                raise PortableFault(1, None)
                                                            value_278 = value_277.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            value_279 = (value_278._fields[4].get() if value_278._addressed & (1 << 4) else value_278._fields[4])
                                                            value_280 = not (value_279)
                                                            value_275 = value_280
                                                        else:
                                                            value_281 = local_t2p_l1107_9cec19b6df_189.get()
                                                            _stmt_stack[-1].append(value_281)
                                                            if value_281.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_282 = value_281._read(2)
                                                            _stmt_stack[-1].append(value_282)
                                                            if value_282 is None:
                                                                raise PortableFault(1, None)
                                                            value_283 = value_282.get()
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = (value_283._fields[2].get() if value_283._addressed & (1 << 2) else value_283._fields[2])
                                                            value_275 = value_284
                                                        local_t2p_l1109_d7d3661532_284 = value_275
                                                    with _roots.heap.statement_context:
                                                        value_286 = local_t2p_l1109_d7d3661532_284
                                                        if value_286:
                                                            with _roots.heap.statement_context:
                                                                value_287 = local_t2p_l1102_f3c56e2d52_3.get()
                                                                if value_287:
                                                                    with _roots.heap.statement_context:
                                                                        value_288 = local_t2p_l1099_8ad209721c_0.get()
                                                                        _stmt_stack[-1].append(value_288)
                                                                        value_289 = _storage._copy_722c8d56560652(value_288, False)
                                                                        _stmt_stack[-1].append(value_289)
                                                                        value_290 = _Cell(value_289)
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = local_t2p_l1100_f951e1fb31_1.get()
                                                                        _stmt_stack[-1].append(value_291)
                                                                        value_292 = _storage._copy_722c8d56560652(value_291, False)
                                                                        _stmt_stack[-1].append(value_292)
                                                                        value_293 = _Cell(value_292)
                                                                        _stmt_stack[-1].append(value_293)
                                                                        value_294 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_290, value_293)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_295 = local_t2p_l1105_9b84fb5548_179.get()
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = local_t2p_l1099_8ad209721c_0.get()
                                                        _stmt_stack[-1].append(value_296)
                                                        if value_296.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_297 = value_296._read(0)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _reference_identity(value_295) == _reference_identity(value_297)
                                                        value_299 = value_298
                                                        if value_298:
                                                            value_300 = local_t2p_l1108_afe448de57_247
                                                            value_301 = value_300 >= 0.0
                                                            value_299 = value_301
                                                        if value_299:
                                                            try:
                                                                value_302 = None
                                                                try:
                                                                    value_304 = local_t2p_l1107_9cec19b6df_189.get()
                                                                    if value_304.tag != 3:
                                                                        raise PortableFault(1, None)
                                                                    value_305 = value_304._read(0)
                                                                    if value_305 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_306 = value_305.get()
                                                                    value_303 = value_306
                                                                except PortableFault as value_307:
                                                                    value_302 = value_307
                                                                    value_303 = None
                                                                value_308 = local_t2p_l1108_afe448de57_247
                                                                value_309 = value_308
                                                                if math.isnan(value_309):
                                                                    value_309 = 0
                                                                elif math.isinf(value_309):
                                                                    value_309 = ((1 << 64) - 1) if value_309 > 0 else 0
                                                                else:
                                                                    value_309 = int(value_309)
                                                                value_310 = int(value_309) & ((1 << 64) - 1)
                                                                value_311 = local_t2p_l1101_34f40f1705_2.get()
                                                                value_312 = _storage._copy_722c8d56560652(value_311, False)
                                                                if value_302 is not None:
                                                                    raise value_302
                                                                if value_310 < 0 or value_310 >= len(value_303.cells):
                                                                    raise PortableFault(1, None)
                                                                value_303.cells[value_310].value = _storage._store_722c8d56560652(value_303.cells[value_310].value, value_312)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_313 = local_t2p_l1099_8ad209721c_0.get()
                                                        _stmt_stack[-1].append(value_313)
                                                        if value_313.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_314 = value_313._read(0)
                                                        _stmt_stack[-1].append(value_314)
                                                        if value_314 is None:
                                                            raise PortableFault(1, None)
                                                        value_315 = value_314.get()
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = (value_315._fields[9].get() if value_315._addressed & (1 << 9) else value_315._fields[9])
                                                        value_317 = not (value_316)
                                                        value_318 = value_317
                                                        if value_317:
                                                            value_319 = local_t2p_l1105_9b84fb5548_179.get()
                                                            _stmt_stack[-1].append(value_319)
                                                            value_320 = local_t2p_l1099_8ad209721c_0.get()
                                                            _stmt_stack[-1].append(value_320)
                                                            if value_320.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_321 = value_320._read(0)
                                                            _stmt_stack[-1].append(value_321)
                                                            value_322 = _reference_identity(value_319) != _reference_identity(value_321)
                                                            value_318 = value_322
                                                        if value_318:
                                                            with _roots.heap.statement_context:
                                                                value_323 = local_t2p_l1102_f3c56e2d52_3.get()
                                                                if value_323:
                                                                    with _roots.heap.statement_context:
                                                                        value_324 = local_t2p_l1100_f951e1fb31_1.get()
                                                                        _stmt_stack[-1].append(value_324)
                                                                        value_325 = _storage._copy_722c8d56560652(value_324, False)
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = _Cell(value_325)
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_326)
                                                                        value_328 = value_327 + ", object is not extensible"
                                                                        value_329 = "Cannot add property " + value_328
                                                                        value_330 = _Cell(value_329)
                                                                        _stmt_stack[-1].append(value_330)
                                                                        value_331 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_330)
                                                                        _stmt_stack[-1].append(value_331)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_332 = local_t2p_l1103_a74c1398dc_51.get()
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _storage._read_tag_bd2038ed2e069f(value_332, _roots.operands[-1])
                                                        value_334 = value_333 == 3
                                                        value_335 = value_334
                                                        if value_334:
                                                            value_336 = local_t2p_l1108_afe448de57_247
                                                            value_337 = local_t2p_l1103_a74c1398dc_51.get()
                                                            _stmt_stack[-1].append(value_337)
                                                            if value_337.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_338 = value_337._read(2)
                                                            _stmt_stack[-1].append(value_338)
                                                            if value_338 is None:
                                                                raise PortableFault(1, None)
                                                            value_339 = value_338.get()
                                                            _stmt_stack[-1].append(value_339)
                                                            value_340 = (value_339._fields[0].get() if value_339._addressed & (1 << 0) else value_339._fields[0])
                                                            value_341 = value_336 >= value_340
                                                            value_335 = value_341
                                                        value_342 = value_335
                                                        if value_335:
                                                            value_343 = local_t2p_l1103_a74c1398dc_51.get()
                                                            _stmt_stack[-1].append(value_343)
                                                            if value_343.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_344 = value_343._read(2)
                                                            _stmt_stack[-1].append(value_344)
                                                            if value_344 is None:
                                                                raise PortableFault(1, None)
                                                            value_345 = value_344.get()
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = (value_345._fields[4].get() if value_345._addressed & (1 << 4) else value_345._fields[4])
                                                            value_347 = not (value_346)
                                                            value_342 = value_347
                                                        if value_342:
                                                            with _roots.heap.statement_context:
                                                                value_348 = local_t2p_l1102_f3c56e2d52_3.get()
                                                                if value_348:
                                                                    with _roots.heap.statement_context:
                                                                        value_349 = local_t2p_l1099_8ad209721c_0.get()
                                                                        _stmt_stack[-1].append(value_349)
                                                                        value_350 = _storage._copy_722c8d56560652(value_349, False)
                                                                        _stmt_stack[-1].append(value_350)
                                                                        value_351 = _Cell(value_350)
                                                                        _stmt_stack[-1].append(value_351)
                                                                        value_352 = "length"
                                                                        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
                                                                        _stmt_stack[-1].append(value_353)
                                                                        state._heap.poll()
                                                                        value_354 = _Cell(value_353)
                                                                        _stmt_stack[-1].append(value_354)
                                                                        value_355 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_351, value_354)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_356 = local_t2p_l1099_8ad209721c_0.get()
                                                        _stmt_stack[-1].append(value_356)
                                                        if value_356.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_357 = value_356._read(0)
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = _Cell(value_357)
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = local_t2p_l1100_f951e1fb31_1.get()
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = _storage._copy_722c8d56560652(value_359, False)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = _Cell(value_360)
                                                        _stmt_stack[-1].append(value_361)
                                                        value_362 = local_t2p_l1101_34f40f1705_2.get()
                                                        _stmt_stack[-1].append(value_362)
                                                        value_363 = _storage._copy_722c8d56560652(value_362, False)
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = _Cell(True)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(True)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = _Cell(True)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_358, value_361, value_364, value_365, value_366, value_367)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                        value_243()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_369 = local_t2p_l1105_9b84fb5548_179.get()
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = local_t2p_l1100_f951e1fb31_1.get()
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = _storage._copy_722c8d56560652(value_371, False)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_370, value_373)
                                    local_t2p_l1110_fb1984120f_374 = value_374
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_376 = local_t2p_l1110_fb1984120f_374
                                    value_377 = value_376 >= 0.0
                                    if value_377:
                                        def value_378():
                                            nonlocal local_t2p_l1106_9c8d00aa3c_183, local_t2p_l1110_fb1984120f_374
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_379 = local_t2p_l1105_9b84fb5548_179.get()
                                                    if value_379 is None:
                                                        raise PortableFault(1, None)
                                                    value_380 = value_379.get()
                                                    value_381 = (value_380._fields[3].get() if value_380._addressed & (1 << 3) else value_380._fields[3])
                                                    if value_381 is None:
                                                        raise PortableFault(1, None)
                                                    value_382 = value_381.get()
                                                    value_383 = local_t2p_l1110_fb1984120f_374
                                                    value_384 = value_383
                                                    if math.isnan(value_384):
                                                        value_384 = 0
                                                    elif math.isinf(value_384):
                                                        value_384 = ((1 << 64) - 1) if value_384 > 0 else 0
                                                    else:
                                                        value_384 = int(value_384)
                                                    value_385 = int(value_384) & ((1 << 64) - 1)
                                                    if value_385 < 0 or value_385 >= len(value_382.cells):
                                                        raise PortableFault(1, None)
                                                    value_386 = value_382.cells[value_385].get()
                                                    local_t2p_l1111_d7942d751b_386 = value_386
                                                    _roots.scopes[-1].append(local_t2p_l1111_d7942d751b_386)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_388 = local_t2p_l1111_d7942d751b_386
                                                    if value_388 is None:
                                                        raise PortableFault(1, None)
                                                    value_389 = value_388.get()
                                                    _stmt_stack[-1].append(value_389)
                                                    value_390 = (value_389._fields[4].get() if value_389._addressed & (1 << 4) else value_389._fields[4])
                                                    if value_390:
                                                        with _roots.heap.statement_context:
                                                            value_391 = local_t2p_l1105_9b84fb5548_179.get()
                                                            _stmt_stack[-1].append(value_391)
                                                            value_392 = _Cell(value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = local_t2p_l1111_d7942d751b_386
                                                            value_394 = _Cell(value_393)
                                                            _stmt_stack[-1].append(value_394)
                                                            value_395 = fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_392, value_394)
                                                        with _roots.heap.statement_context:
                                                            value_396 = local_t2p_l1111_d7942d751b_386
                                                            if value_396 is None:
                                                                raise PortableFault(1, None)
                                                            value_397 = value_396.get()
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = (value_397._fields[8].get() if value_397._addressed & (1 << 8) else value_397._fields[8])
                                                            value_399 = value_398 != ""
                                                            if value_399:
                                                                with _roots.heap.statement_context:
                                                                    value_400 = local_t2p_l1111_d7942d751b_386
                                                                    if value_400 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_401 = value_400.get()
                                                                    _stmt_stack[-1].append(value_401)
                                                                    value_402 = (value_401._fields[8].get() if value_401._addressed & (1 << 8) else value_401._fields[8])
                                                                    value_403 = value_402 + " needs its original builtin setter protocol"
                                                                    value_404 = "t2p: " + value_403
                                                                    value_405 = _Cell(value_404)
                                                                    _stmt_stack[-1].append(value_405)
                                                                    value_406 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_405)
                                                                    _stmt_stack[-1].append(value_406)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_407 = local_t2p_l1111_d7942d751b_386
                                                            if value_407 is None:
                                                                raise PortableFault(1, None)
                                                            value_408 = value_407.get()
                                                            _stmt_stack[-1].append(value_408)
                                                            value_409 = (value_408._fields[3].get() if value_408._addressed & (1 << 3) else value_408._fields[3])
                                                            _stmt_stack[-1].append(value_409)
                                                            value_410 = _storage._read_tag_722c8d56560652(value_409, _roots.operands[-1])
                                                            value_411 = value_410 == 0
                                                            if value_411:
                                                                with _roots.heap.statement_context:
                                                                    value_412 = local_t2p_l1102_f3c56e2d52_3.get()
                                                                    value_413 = not (value_412)
                                                                    if value_413:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_414 = local_t2p_l1103_a74c1398dc_51.get()
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = _storage._read_tag_bd2038ed2e069f(value_414, _roots.operands[-1])
                                                                    value_416 = value_415 == 3
                                                                    if value_416:
                                                                        with _roots.heap.statement_context:
                                                                            value_417 = local_t2p_l1100_f951e1fb31_1.get()
                                                                            _stmt_stack[-1].append(value_417)
                                                                            value_418 = _storage._copy_722c8d56560652(value_417, False)
                                                                            _stmt_stack[-1].append(value_418)
                                                                            value_419 = _Cell(value_418)
                                                                            _stmt_stack[-1].append(value_419)
                                                                            value_420 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_419)
                                                                            value_421 = value_420 + " of [object Array] which has only a getter"
                                                                            value_422 = "Cannot set property " + value_421
                                                                            value_423 = _Cell(value_422)
                                                                            _stmt_stack[-1].append(value_423)
                                                                            value_424 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_423)
                                                                            _stmt_stack[-1].append(value_424)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_425 = local_t2p_l1103_a74c1398dc_51.get()
                                                                    _stmt_stack[-1].append(value_425)
                                                                    value_426 = _storage._read_tag_bd2038ed2e069f(value_425, _roots.operands[-1])
                                                                    value_427 = value_426 == 31
                                                                    if value_427:
                                                                        with _roots.heap.statement_context:
                                                                            value_428 = local_t2p_l1100_f951e1fb31_1.get()
                                                                            _stmt_stack[-1].append(value_428)
                                                                            value_429 = _storage._copy_722c8d56560652(value_428, False)
                                                                            _stmt_stack[-1].append(value_429)
                                                                            value_430 = _Cell(value_429)
                                                                            _stmt_stack[-1].append(value_430)
                                                                            value_431 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_430)
                                                                            value_432 = value_431 + " of #<Object> which has only a getter"
                                                                            value_433 = "Cannot set property " + value_432
                                                                            value_434 = _Cell(value_433)
                                                                            _stmt_stack[-1].append(value_434)
                                                                            value_435 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_434)
                                                                            _stmt_stack[-1].append(value_435)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_436 = local_t2p_l1103_a74c1398dc_51.get()
                                                                    _stmt_stack[-1].append(value_436)
                                                                    value_437 = _storage._read_tag_bd2038ed2e069f(value_436, _roots.operands[-1])
                                                                    value_438 = value_437 == 14
                                                                    if value_438:
                                                                        with _roots.heap.statement_context:
                                                                            value_439 = local_t2p_l1100_f951e1fb31_1.get()
                                                                            _stmt_stack[-1].append(value_439)
                                                                            value_440 = _storage._copy_722c8d56560652(value_439, False)
                                                                            _stmt_stack[-1].append(value_440)
                                                                            value_441 = _Cell(value_440)
                                                                            _stmt_stack[-1].append(value_441)
                                                                            value_442 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_441)
                                                                            value_443 = value_442 + " of #<Object> which has only a getter"
                                                                            value_444 = "Cannot set property " + value_443
                                                                            value_445 = _Cell(value_444)
                                                                            _stmt_stack[-1].append(value_445)
                                                                            value_446 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_445)
                                                                            _stmt_stack[-1].append(value_446)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_447 = local_t2p_l1100_f951e1fb31_1.get()
                                                                    _stmt_stack[-1].append(value_447)
                                                                    value_448 = _storage._copy_722c8d56560652(value_447, False)
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = _Cell(value_448)
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_449)
                                                                    value_451 = "Cannot set property " + value_450
                                                                    value_452 = local_t2p_l1099_8ad209721c_0.get()
                                                                    _stmt_stack[-1].append(value_452)
                                                                    value_453 = _storage._copy_722c8d56560652(value_452, False)
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = _Cell(value_453)
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_454)
                                                                    value_456 = value_455 + " which has only a getter"
                                                                    value_457 = " of " + value_456
                                                                    value_458 = value_451 + value_457
                                                                    value_459 = _Cell(value_458)
                                                                    _stmt_stack[-1].append(value_459)
                                                                    value_460 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_459)
                                                                    _stmt_stack[-1].append(value_460)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_461 = local_t2p_l1111_d7942d751b_386
                                                            if value_461 is None:
                                                                raise PortableFault(1, None)
                                                            value_462 = value_461.get()
                                                            _stmt_stack[-1].append(value_462)
                                                            value_463 = (value_462._fields[3].get() if value_462._addressed & (1 << 3) else value_462._fields[3])
                                                            _stmt_stack[-1].append(value_463)
                                                            value_464 = _storage._copy_722c8d56560652(value_463, False)
                                                            _stmt_stack[-1].append(value_464)
                                                            value_465 = _Cell(value_464)
                                                            _stmt_stack[-1].append(value_465)
                                                            value_466 = local_t2p_l1099_8ad209721c_0.get()
                                                            _stmt_stack[-1].append(value_466)
                                                            value_467 = _storage._copy_722c8d56560652(value_466, False)
                                                            _stmt_stack[-1].append(value_467)
                                                            value_468 = _Cell(value_467)
                                                            _stmt_stack[-1].append(value_468)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_469 = local_t2p_l1101_34f40f1705_2.get()
                                                                    value_470 = _storage._copy_722c8d56560652(value_469, False)
                                                                    value_471 = _Cell(value_470)
                                                                    value_472 = _Vector([value_471], 1)
                                                                    local_t2p_l1112_37cf3d75dc_472 = _roots.bind(_Cell(value_472))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_474 = _roots.keep(local_t2p_l1112_37cf3d75dc_472)
                                                                value_475 = value_474
                                                            value_476 = _Cell(value_475)
                                                            _stmt_stack[-1].append(value_476)
                                                            value_477 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_465, value_468, value_476)
                                                            _stmt_stack[-1].append(value_477)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_478 = local_t2p_l1111_d7942d751b_386
                                                    if value_478 is None:
                                                        raise PortableFault(1, None)
                                                    value_479 = value_478.get()
                                                    _stmt_stack[-1].append(value_479)
                                                    value_480 = (value_479._fields[6].get() if value_479._addressed & (1 << 6) else value_479._fields[6])
                                                    value_481 = not (value_480)
                                                    if value_481:
                                                        with _roots.heap.statement_context:
                                                            value_482 = local_t2p_l1102_f3c56e2d52_3.get()
                                                            if value_482:
                                                                with _roots.heap.statement_context:
                                                                    value_483 = local_t2p_l1099_8ad209721c_0.get()
                                                                    _stmt_stack[-1].append(value_483)
                                                                    value_484 = _storage._copy_722c8d56560652(value_483, False)
                                                                    _stmt_stack[-1].append(value_484)
                                                                    value_485 = _Cell(value_484)
                                                                    _stmt_stack[-1].append(value_485)
                                                                    value_486 = local_t2p_l1100_f951e1fb31_1.get()
                                                                    _stmt_stack[-1].append(value_486)
                                                                    value_487 = _storage._copy_722c8d56560652(value_486, False)
                                                                    _stmt_stack[-1].append(value_487)
                                                                    value_488 = _Cell(value_487)
                                                                    _stmt_stack[-1].append(value_488)
                                                                    value_489 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_485, value_488)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_490 = local_t2p_l1105_9b84fb5548_179.get()
                                                    _stmt_stack[-1].append(value_490)
                                                    value_491 = local_t2p_l1099_8ad209721c_0.get()
                                                    _stmt_stack[-1].append(value_491)
                                                    if value_491.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_492 = value_491._read(0)
                                                    _stmt_stack[-1].append(value_492)
                                                    value_493 = _reference_identity(value_490) == _reference_identity(value_492)
                                                    if value_493:
                                                        with _roots.heap.statement_context:
                                                            value_494 = local_t2p_l1107_9cec19b6df_189.get()
                                                            _stmt_stack[-1].append(value_494)
                                                            value_495 = _storage._read_tag_bd2038ed2e069f(value_494, _roots.operands[-1])
                                                            value_496 = value_495 == 31
                                                            value_497 = value_496
                                                            if value_496:
                                                                value_498 = local_t2p_l1100_f951e1fb31_1.get()
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = _storage._read_tag_722c8d56560652(value_498, _roots.operands[-1])
                                                                value_500 = value_499 == 4
                                                                value_497 = value_500
                                                            if value_497:
                                                                with _roots.heap.statement_context:
                                                                    value_501 = local_t2p_l1105_9b84fb5548_179.get()
                                                                    _stmt_stack[-1].append(value_501)
                                                                    value_502 = _Cell(value_501)
                                                                    _stmt_stack[-1].append(value_502)
                                                                    value_503 = local_t2p_l1100_f951e1fb31_1.get()
                                                                    _stmt_stack[-1].append(value_503)
                                                                    if value_503.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_504 = value_503._read(0)
                                                                    value_505 = _Cell(value_504)
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = local_t2p_l1101_34f40f1705_2.get()
                                                                    _stmt_stack[-1].append(value_506)
                                                                    value_507 = _storage._copy_722c8d56560652(value_506, False)
                                                                    _stmt_stack[-1].append(value_507)
                                                                    value_508 = _Cell(value_507)
                                                                    _stmt_stack[-1].append(value_508)
                                                                    value_509 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517(state, value_502, value_505, value_508)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_510 = None
                                                            try:
                                                                value_512 = local_t2p_l1105_9b84fb5548_179.get()
                                                                _stmt_stack[-1].append(value_512)
                                                                if value_512 is None:
                                                                    raise PortableFault(1, None)
                                                                value_513 = value_512.get()
                                                                _stmt_stack[-1].append(value_513)
                                                                value_514 = (value_513._fields[3].get() if value_513._addressed & (1 << 3) else value_513._fields[3])
                                                                _stmt_stack[-1].append(value_514)
                                                                if value_514 is None:
                                                                    raise PortableFault(1, None)
                                                                value_515 = value_514.get()
                                                                _stmt_stack[-1].append(value_515)
                                                                value_511 = value_515
                                                            except PortableFault as value_516:
                                                                value_510 = value_516
                                                                value_511 = None
                                                            value_517 = local_t2p_l1110_fb1984120f_374
                                                            value_518 = value_517
                                                            if math.isnan(value_518):
                                                                value_518 = 0
                                                            elif math.isinf(value_518):
                                                                value_518 = ((1 << 64) - 1) if value_518 > 0 else 0
                                                            else:
                                                                value_518 = int(value_518)
                                                            value_519 = int(value_518) & ((1 << 64) - 1)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_520 = local_t2p_l1100_f951e1fb31_1.get()
                                                                    value_521 = _storage._copy_722c8d56560652(value_520, False)
                                                                    value_522 = local_t2p_l1101_34f40f1705_2.get()
                                                                    value_523 = _storage._copy_722c8d56560652(value_522, False)
                                                                    value_524 = local_t2p_l1111_d7942d751b_386
                                                                    if value_524 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_525 = value_524.get()
                                                                    value_526 = (value_525._fields[2].get() if value_525._addressed & (1 << 2) else value_525._fields[2])
                                                                    value_527 = _storage._copy_722c8d56560652(value_526, False)
                                                                    value_528 = local_t2p_l1111_d7942d751b_386
                                                                    if value_528 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_529 = value_528.get()
                                                                    value_530 = (value_529._fields[3].get() if value_529._addressed & (1 << 3) else value_529._fields[3])
                                                                    value_531 = _storage._copy_722c8d56560652(value_530, False)
                                                                    value_532 = local_t2p_l1111_d7942d751b_386
                                                                    if value_532 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_533 = value_532.get()
                                                                    value_534 = (value_533._fields[5].get() if value_533._addressed & (1 << 5) else value_533._fields[5])
                                                                    value_535 = local_t2p_l1111_d7942d751b_386
                                                                    if value_535 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_536 = value_535.get()
                                                                    value_537 = (value_536._fields[7].get() if value_536._addressed & (1 << 7) else value_536._fields[7])
                                                                    value_538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_521, value_523, value_527, value_531, False, value_534, True, value_537, "")
                                                                    local_t2p_l1113_b2a2107126_538 = _roots.bind(_Cell(value_538))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_540 = _roots.keep(local_t2p_l1113_b2a2107126_538)
                                                                value_541 = value_540
                                                            if value_510 is not None:
                                                                raise value_510
                                                            if value_519 < 0 or value_519 >= len(value_511.cells):
                                                                raise PortableFault(1, None)
                                                            value_511.cells[value_519].value = value_541
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_542 = local_t2p_l1099_8ad209721c_0.get()
                                                    _stmt_stack[-1].append(value_542)
                                                    if value_542.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_543 = value_542._read(0)
                                                    _stmt_stack[-1].append(value_543)
                                                    if value_543 is None:
                                                        raise PortableFault(1, None)
                                                    value_544 = value_543.get()
                                                    _stmt_stack[-1].append(value_544)
                                                    value_545 = (value_544._fields[9].get() if value_544._addressed & (1 << 9) else value_544._fields[9])
                                                    value_546 = not (value_545)
                                                    if value_546:
                                                        with _roots.heap.statement_context:
                                                            value_547 = local_t2p_l1102_f3c56e2d52_3.get()
                                                            if value_547:
                                                                with _roots.heap.statement_context:
                                                                    value_548 = local_t2p_l1100_f951e1fb31_1.get()
                                                                    _stmt_stack[-1].append(value_548)
                                                                    value_549 = _storage._copy_722c8d56560652(value_548, False)
                                                                    _stmt_stack[-1].append(value_549)
                                                                    value_550 = _Cell(value_549)
                                                                    _stmt_stack[-1].append(value_550)
                                                                    value_551 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_550)
                                                                    value_552 = value_551 + ", object is not extensible"
                                                                    value_553 = "Cannot add property " + value_552
                                                                    value_554 = _Cell(value_553)
                                                                    _stmt_stack[-1].append(value_554)
                                                                    value_555 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_554)
                                                                    _stmt_stack[-1].append(value_555)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_556 = local_t2p_l1103_a74c1398dc_51.get()
                                                    _stmt_stack[-1].append(value_556)
                                                    value_557 = _storage._read_tag_bd2038ed2e069f(value_556, _roots.operands[-1])
                                                    value_558 = value_557 == 3
                                                    value_559 = value_558
                                                    if value_558:
                                                        value_560 = local_t2p_l1100_f951e1fb31_1.get()
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = _storage._read_tag_722c8d56560652(value_560, _roots.operands[-1])
                                                        value_562 = value_561 == 4
                                                        value_559 = value_562
                                                    value_563 = value_559
                                                    if value_559:
                                                        value_564 = local_t2p_l1100_f951e1fb31_1.get()
                                                        _stmt_stack[-1].append(value_564)
                                                        if value_564.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_565 = value_564._read(0)
                                                        value_566 = _Cell(value_565)
                                                        _stmt_stack[-1].append(value_566)
                                                        value_567 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_566)
                                                        value_568 = local_t2p_l1103_a74c1398dc_51.get()
                                                        _stmt_stack[-1].append(value_568)
                                                        if value_568.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_569 = value_568._read(2)
                                                        _stmt_stack[-1].append(value_569)
                                                        if value_569 is None:
                                                            raise PortableFault(1, None)
                                                        value_570 = value_569.get()
                                                        _stmt_stack[-1].append(value_570)
                                                        value_571 = (value_570._fields[0].get() if value_570._addressed & (1 << 0) else value_570._fields[0])
                                                        value_572 = value_567 >= value_571
                                                        value_563 = value_572
                                                    value_573 = value_563
                                                    if value_563:
                                                        value_574 = local_t2p_l1103_a74c1398dc_51.get()
                                                        _stmt_stack[-1].append(value_574)
                                                        if value_574.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_575 = value_574._read(2)
                                                        _stmt_stack[-1].append(value_575)
                                                        if value_575 is None:
                                                            raise PortableFault(1, None)
                                                        value_576 = value_575.get()
                                                        _stmt_stack[-1].append(value_576)
                                                        value_577 = (value_576._fields[4].get() if value_576._addressed & (1 << 4) else value_576._fields[4])
                                                        value_578 = not (value_577)
                                                        value_573 = value_578
                                                    if value_573:
                                                        with _roots.heap.statement_context:
                                                            value_579 = local_t2p_l1102_f3c56e2d52_3.get()
                                                            if value_579:
                                                                with _roots.heap.statement_context:
                                                                    value_580 = local_t2p_l1099_8ad209721c_0.get()
                                                                    _stmt_stack[-1].append(value_580)
                                                                    value_581 = _storage._copy_722c8d56560652(value_580, False)
                                                                    _stmt_stack[-1].append(value_581)
                                                                    value_582 = _Cell(value_581)
                                                                    _stmt_stack[-1].append(value_582)
                                                                    value_583 = "length"
                                                                    value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                                    _stmt_stack[-1].append(value_584)
                                                                    state._heap.poll()
                                                                    value_585 = _Cell(value_584)
                                                                    _stmt_stack[-1].append(value_585)
                                                                    value_586 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_582, value_585)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_587 = local_t2p_l1099_8ad209721c_0.get()
                                                    _stmt_stack[-1].append(value_587)
                                                    if value_587.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_588 = value_587._read(0)
                                                    _stmt_stack[-1].append(value_588)
                                                    value_589 = _Cell(value_588)
                                                    _stmt_stack[-1].append(value_589)
                                                    value_590 = local_t2p_l1100_f951e1fb31_1.get()
                                                    _stmt_stack[-1].append(value_590)
                                                    value_591 = _storage._copy_722c8d56560652(value_590, False)
                                                    _stmt_stack[-1].append(value_591)
                                                    value_592 = _Cell(value_591)
                                                    _stmt_stack[-1].append(value_592)
                                                    value_593 = local_t2p_l1101_34f40f1705_2.get()
                                                    _stmt_stack[-1].append(value_593)
                                                    value_594 = _storage._copy_722c8d56560652(value_593, False)
                                                    _stmt_stack[-1].append(value_594)
                                                    value_595 = _Cell(value_594)
                                                    _stmt_stack[-1].append(value_595)
                                                    value_596 = _Cell(True)
                                                    _stmt_stack[-1].append(value_596)
                                                    value_597 = _Cell(True)
                                                    _stmt_stack[-1].append(value_597)
                                                    value_598 = _Cell(True)
                                                    _stmt_stack[-1].append(value_598)
                                                    value_599 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_589, value_592, value_595, value_596, value_597, value_598)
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
                                        value_378()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_600 = local_t2p_l1105_9b84fb5548_179.get()
                                    _stmt_stack[-1].append(value_600)
                                    value_601 = _Cell(value_600)
                                    _stmt_stack[-1].append(value_601)
                                    value_602 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_601)
                                    _stmt_stack[-1].append(value_602)
                                    local_t2p_l1114_b0fac9944d_602 = value_602
                                    _roots.scopes[-1].append(local_t2p_l1114_b0fac9944d_602)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_604 = local_t2p_l1114_b0fac9944d_602
                                    value_605 = _storage._read_tag_722c8d56560652(value_604, _roots.operands[-1])
                                    value_606 = value_605 != 7
                                    if value_606:
                                        def value_607():
                                            nonlocal local_t2p_l1106_9c8d00aa3c_183, local_t2p_l1110_fb1984120f_374
                                            with _roots.heap.statement_context:
                                                value_608 = local_t2p_l1099_8ad209721c_0.get()
                                                _stmt_stack[-1].append(value_608)
                                                if value_608.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_609 = value_608._read(0)
                                                _stmt_stack[-1].append(value_609)
                                                if value_609 is None:
                                                    raise PortableFault(1, None)
                                                value_610 = value_609.get()
                                                _stmt_stack[-1].append(value_610)
                                                value_611 = (value_610._fields[9].get() if value_610._addressed & (1 << 9) else value_610._fields[9])
                                                value_612 = not (value_611)
                                                if value_612:
                                                    with _roots.heap.statement_context:
                                                        value_613 = local_t2p_l1102_f3c56e2d52_3.get()
                                                        if value_613:
                                                            with _roots.heap.statement_context:
                                                                value_614 = local_t2p_l1100_f951e1fb31_1.get()
                                                                _stmt_stack[-1].append(value_614)
                                                                value_615 = _storage._copy_722c8d56560652(value_614, False)
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = _Cell(value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_616)
                                                                value_618 = value_617 + ", object is not extensible"
                                                                value_619 = "Cannot add property " + value_618
                                                                value_620 = _Cell(value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_620)
                                                                _stmt_stack[-1].append(value_621)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_622 = local_t2p_l1103_a74c1398dc_51.get()
                                                _stmt_stack[-1].append(value_622)
                                                value_623 = _storage._read_tag_bd2038ed2e069f(value_622, _roots.operands[-1])
                                                value_624 = value_623 == 3
                                                value_625 = value_624
                                                if value_624:
                                                    value_626 = local_t2p_l1100_f951e1fb31_1.get()
                                                    _stmt_stack[-1].append(value_626)
                                                    value_627 = _storage._read_tag_722c8d56560652(value_626, _roots.operands[-1])
                                                    value_628 = value_627 == 4
                                                    value_625 = value_628
                                                value_629 = value_625
                                                if value_625:
                                                    value_630 = local_t2p_l1100_f951e1fb31_1.get()
                                                    _stmt_stack[-1].append(value_630)
                                                    if value_630.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_631 = value_630._read(0)
                                                    value_632 = _Cell(value_631)
                                                    _stmt_stack[-1].append(value_632)
                                                    value_633 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_632)
                                                    value_634 = local_t2p_l1103_a74c1398dc_51.get()
                                                    _stmt_stack[-1].append(value_634)
                                                    if value_634.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_635 = value_634._read(2)
                                                    _stmt_stack[-1].append(value_635)
                                                    if value_635 is None:
                                                        raise PortableFault(1, None)
                                                    value_636 = value_635.get()
                                                    _stmt_stack[-1].append(value_636)
                                                    value_637 = (value_636._fields[0].get() if value_636._addressed & (1 << 0) else value_636._fields[0])
                                                    value_638 = value_633 >= value_637
                                                    value_629 = value_638
                                                value_639 = value_629
                                                if value_629:
                                                    value_640 = local_t2p_l1103_a74c1398dc_51.get()
                                                    _stmt_stack[-1].append(value_640)
                                                    if value_640.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_641 = value_640._read(2)
                                                    _stmt_stack[-1].append(value_641)
                                                    if value_641 is None:
                                                        raise PortableFault(1, None)
                                                    value_642 = value_641.get()
                                                    _stmt_stack[-1].append(value_642)
                                                    value_643 = (value_642._fields[4].get() if value_642._addressed & (1 << 4) else value_642._fields[4])
                                                    value_644 = not (value_643)
                                                    value_639 = value_644
                                                if value_639:
                                                    with _roots.heap.statement_context:
                                                        value_645 = local_t2p_l1102_f3c56e2d52_3.get()
                                                        if value_645:
                                                            with _roots.heap.statement_context:
                                                                value_646 = local_t2p_l1099_8ad209721c_0.get()
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = _storage._copy_722c8d56560652(value_646, False)
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = _Cell(value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = "length"
                                                                value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_649,))
                                                                _stmt_stack[-1].append(value_650)
                                                                state._heap.poll()
                                                                value_651 = _Cell(value_650)
                                                                _stmt_stack[-1].append(value_651)
                                                                value_652 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_648, value_651)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_653 = local_t2p_l1106_9c8d00aa3c_183
                                                if value_653:
                                                    with _roots.heap.statement_context:
                                                        value_654 = local_t2p_l1099_8ad209721c_0.get()
                                                        _stmt_stack[-1].append(value_654)
                                                        if value_654.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_655 = value_654._read(0)
                                                        _stmt_stack[-1].append(value_655)
                                                        value_656 = _Cell(value_655)
                                                        _stmt_stack[-1].append(value_656)
                                                        value_657 = local_t2p_l1100_f951e1fb31_1.get()
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = _storage._copy_722c8d56560652(value_657, False)
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = _Cell(value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = local_t2p_l1101_34f40f1705_2.get()
                                                        _stmt_stack[-1].append(value_660)
                                                        value_661 = _storage._copy_722c8d56560652(value_660, False)
                                                        _stmt_stack[-1].append(value_661)
                                                        value_662 = _Cell(value_661)
                                                        _stmt_stack[-1].append(value_662)
                                                        value_663 = _Cell(True)
                                                        _stmt_stack[-1].append(value_663)
                                                        value_664 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_656, value_659, value_662, value_663)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_665 = local_t2p_l1099_8ad209721c_0.get()
                                                        _stmt_stack[-1].append(value_665)
                                                        if value_665.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_666 = value_665._read(0)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = _Cell(value_666)
                                                        _stmt_stack[-1].append(value_667)
                                                        value_668 = local_t2p_l1100_f951e1fb31_1.get()
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = _storage._copy_722c8d56560652(value_668, False)
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = _Cell(value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = local_t2p_l1101_34f40f1705_2.get()
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = _storage._copy_722c8d56560652(value_671, False)
                                                        _stmt_stack[-1].append(value_672)
                                                        value_673 = _Cell(value_672)
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = _Cell(True)
                                                        _stmt_stack[-1].append(value_674)
                                                        value_675 = _Cell(True)
                                                        _stmt_stack[-1].append(value_675)
                                                        value_676 = _Cell(True)
                                                        _stmt_stack[-1].append(value_676)
                                                        value_677 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_667, value_670, value_673, value_674, value_675, value_676)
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
                                        value_607()
                                    else:
                                        pass
                                try:
                                    value_678 = local_t2p_l1114_b0fac9944d_602
                                    if value_678.tag != 7:
                                        raise PortableFault(1, None)
                                    value_679 = value_678._read(0)
                                    local_t2p_l1105_9b84fb5548_179.value = value_679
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, local_t2p_l1137_12b0df9f81_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65"
    with state._heap.frame(state, (local_t2p_l1137_12b0df9f81_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1137_12b0df9f81_0.get()
                value_3 = value_2 == 0.0
                if value_3:
                    value_4 = 1.0
                else:
                    value_5 = local_t2p_l1137_12b0df9f81_0.get()
                    value_6 = value_5 == 3.0
                    if value_6:
                        value_7 = 8.0
                    else:
                        value_7 = 4.0
                    value_4 = value_7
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

_linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900 = False
def fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900(state, local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2, local_t2p_l1332_d3a753b02b_3):
    "Generated function: fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900"
    global _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_732_d343dd0900 = True
    with state._heap.frame(state, (local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2, local_t2p_l1332_d3a753b02b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1329_27b9b079a7_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1330_c9453930cf_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1331_4485f46601_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1332_d3a753b02b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = value_16.clone() if value_16 is not None else None
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_6, value_8, value_10, value_11, value_12, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l1333_9295fcca58_21 = value_21
                _roots.scopes[-1].append(local_t2p_l1333_9295fcca58_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1333_9295fcca58_21
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 == 7
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l1333_9295fcca58_21
                            if value_28.tag != 7:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_27 = value_30
                        except PortableFault as value_31:
                            value_26 = value_31
                            value_27 = None
                        value_32 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(0).value = _storage._store_722c8d56560652(value_27._cell(0).value, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l1333_9295fcca58_21
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52 = False
def fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52(state, local_t2p_l1484_3f2dd37de8_0, local_t2p_l1485_573a8904c7_1, local_t2p_l1486_be99b795f5_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52"
    global _linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGetSuperKey_92179____c0c2a18c52 = True
    with state._heap.frame(state, (local_t2p_l1484_3f2dd37de8_0, local_t2p_l1485_573a8904c7_1, local_t2p_l1486_be99b795f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1484_3f2dd37de8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing class home object for super")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1484_3f2dd37de8_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1487_b1015d86fd_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1487_b1015d86fd_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1485_573a8904c7_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l1488_22110936e9_17 = value_17
                _roots.scopes[-1].append(local_t2p_l1488_22110936e9_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1487_b1015d86fd_12
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 == 1
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1487_b1015d86fd_12
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1488_22110936e9_17
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_27)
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
                value_29 = local_t2p_l1487_b1015d86fd_12
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1488_22110936e9_17
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1486_be99b795f5_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_31, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445 = False
def fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state):
    "Generated function: fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445"
    global _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_ce16abd79699d0(value_1, _roots.operands[-1])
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
                        value_6 = value_5.invoke("TypeError")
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
                value_7 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("TypeError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008 = False
def fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008(state, local_t2p_l1689_c3f853fbdd_0, local_t2p_l1690_235914cbbd_1):
    "Generated function: fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008"
    global _linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008 = True
    with state._heap.frame(state, (local_t2p_l1689_c3f853fbdd_0, local_t2p_l1690_235914cbbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1689_c3f853fbdd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    try:
                        value_6 = local_t2p_l1689_c3f853fbdd_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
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
                value_8 = local_t2p_l1689_c3f853fbdd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l1689_c3f853fbdd_0.get()
                            if value_11.tag != 7:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                            value_15 = _storage._copy_bd2038ed2e069f(value_14, False)
                            local_t2p_l1691_5103abea50_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1691_5103abea50_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l1691_5103abea50_15
                            value_18 = _storage._read_tag_bd2038ed2e069f(value_17, _roots.operands[-1])
                            value_19 = value_18 == 21
                            value_20 = value_19
                            if value_19:
                                value_21 = local_t2p_l1691_5103abea50_15
                                if value_21.tag != 21:
                                    raise PortableFault(1, None)
                                value_22 = value_21._read(0)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                                value_24 = value_23 == 6
                                value_20 = value_24
                            if value_20:
                                try:
                                    value_25 = local_t2p_l1691_5103abea50_15
                                    if value_25.tag != 21:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _roots.operands[0].append(value_27)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1690_235914cbbd_1.get()
                value_29 = value_28 == "[Symbol.toPrimitive]"
                if value_29:
                    value_30 = "Symbol.prototype [ @@toPrimitive ] requires that 'this' be a Symbol"
                else:
                    value_31 = local_t2p_l1690_235914cbbd_1.get()
                    value_32 = value_31 + " requires that 'this' be a Symbol"
                    value_33 = "Symbol.prototype." + value_32
                    value_30 = value_33
                value_34 = _Cell(value_30)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16 = False
def fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16(state, local_t2p_l1746_0f8e5d6a4a_0, local_t2p_l1747_13cc937230_1, local_t2p_l1748_bf64237973_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16"
    global _linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16 = True
    with state._heap.frame(state, (local_t2p_l1746_0f8e5d6a4a_0, local_t2p_l1747_13cc937230_1, local_t2p_l1748_bf64237973_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1747_13cc937230_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_6)
                local_t2p_l1749_56fde570e9_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1747_13cc937230_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 6
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1747_13cc937230_1.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 6:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                        if value_15:
                            value_17 = local_t2p_l1747_13cc937230_1.get()
                            _stmt_stack[-1].append(value_17)
                            if value_17.tag != 6:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                            value_21 = "[" + value_20
                            value_22 = value_21 + "]"
                            value_16 = value_22
                        else:
                            value_16 = ""
                        local_t2p_l1749_56fde570e9_7 = value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l1748_bf64237973_2.get()
                value_24 = value_23 == "get"
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l1748_bf64237973_2.get()
                    value_27 = value_26 == "set"
                    value_25 = value_27
                if value_25:
                    try:
                        value_28 = local_t2p_l1748_bf64237973_2.get()
                        value_29 = value_28 + " "
                        value_30 = local_t2p_l1749_56fde570e9_7
                        value_31 = value_29 + value_30
                        local_t2p_l1749_56fde570e9_7 = value_31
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
                value_32 = local_t2p_l1746_0f8e5d6a4a_0.get()
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
                value_35 = _storage._copy_bd2038ed2e069f(value_34, False)
                local_t2p_l1750_e488db930d_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1750_e488db930d_35)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1750_e488db930d_35
                value_38 = _storage._read_tag_bd2038ed2e069f(value_37, _roots.operands[-1])
                value_39 = value_38 == 5
                if value_39:
                    try:
                        value_40 = None
                        try:
                            value_42 = local_t2p_l1746_0f8e5d6a4a_0.get()
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_41 = value_43
                        except PortableFault as value_44:
                            value_40 = value_44
                            value_41 = None
                        value_45 = local_t2p_l1749_56fde570e9_7
                        value_46 = value_45
                        value_47 = local_t2p_l1750_e488db930d_35
                        if value_47.tag != 5:
                            raise PortableFault(1, None)
                        value_48 = value_47._read(1)
                        value_49 = value_48
                        value_50 = local_t2p_l1750_e488db930d_35
                        if value_50.tag != 5:
                            raise PortableFault(1, None)
                        value_51 = value_50._read(2)
                        value_52 = value_51
                        value_53 = local_t2p_l1750_e488db930d_35
                        if value_53.tag != 5:
                            raise PortableFault(1, None)
                        value_54 = value_53._read(3)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (value_46, value_49, value_52, value_55,))
                        if value_40 is not None:
                            raise value_40
                        value_41._cell(6).value = _storage._store_bd2038ed2e069f(value_41._cell(6).value, value_56)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l1750_e488db930d_35
                        value_58 = _storage._read_tag_bd2038ed2e069f(value_57, _roots.operands[-1])
                        value_59 = value_58 == 4
                        if value_59:
                            try:
                                value_60 = None
                                try:
                                    value_62 = local_t2p_l1746_0f8e5d6a4a_0.get()
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_61 = value_63
                                except PortableFault as value_64:
                                    value_60 = value_64
                                    value_61 = None
                                value_65 = local_t2p_l1749_56fde570e9_7
                                value_66 = value_65
                                value_67 = local_t2p_l1750_e488db930d_35
                                if value_67.tag != 4:
                                    raise PortableFault(1, None)
                                value_68 = value_67._read(1)
                                value_69 = value_68
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (value_66, value_69,))
                                if value_60 is not None:
                                    raise value_60
                                value_61._cell(6).value = _storage._store_bd2038ed2e069f(value_61._cell(6).value, value_70)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l1750_e488db930d_35
                                value_72 = _storage._read_tag_bd2038ed2e069f(value_71, _roots.operands[-1])
                                value_73 = value_72 == 7
                                if value_73:
                                    try:
                                        value_74 = None
                                        try:
                                            value_76 = local_t2p_l1746_0f8e5d6a4a_0.get()
                                            if value_76 is None:
                                                raise PortableFault(1, None)
                                            value_77 = value_76.get()
                                            value_75 = value_77
                                        except PortableFault as value_78:
                                            value_74 = value_78
                                            value_75 = None
                                        value_79 = local_t2p_l1749_56fde570e9_7
                                        value_80 = value_79
                                        value_81 = local_t2p_l1750_e488db930d_35
                                        if value_81.tag != 7:
                                            raise PortableFault(1, None)
                                        value_82 = value_81._read(1)
                                        value_83 = value_82
                                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (value_80, value_83,))
                                        if value_74 is not None:
                                            raise value_74
                                        value_75._cell(6).value = _storage._store_bd2038ed2e069f(value_75._cell(6).value, value_84)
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
                value_85 = local_t2p_l1746_0f8e5d6a4a_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("name")
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l1749_56fde570e9_7
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                _stmt_stack[-1].append(value_90)
                state._heap.poll()
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(False)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(False)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_86, value_87, value_91, value_92, value_93, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee = False
def fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee(state, local_t2p_l1801_9eb8df6596_0, local_t2p_l1802_17c11b5b6a_1):
    "Generated function: fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee"
    global _linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee = True
    with state._heap.frame(state, (local_t2p_l1801_9eb8df6596_0, local_t2p_l1802_17c11b5b6a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1801_9eb8df6596_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 2
                if value_5:
                    try:
                        value_6 = local_t2p_l1801_9eb8df6596_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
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
                value_8 = local_t2p_l1801_9eb8df6596_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l1801_9eb8df6596_0.get()
                            if value_11.tag != 7:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                            value_15 = _storage._copy_bd2038ed2e069f(value_14, False)
                            local_t2p_l1803_f4c2f3757b_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1803_f4c2f3757b_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l1803_f4c2f3757b_15
                            value_18 = _storage._read_tag_bd2038ed2e069f(value_17, _roots.operands[-1])
                            value_19 = value_18 == 21
                            value_20 = value_19
                            if value_19:
                                value_21 = local_t2p_l1803_f4c2f3757b_15
                                if value_21.tag != 21:
                                    raise PortableFault(1, None)
                                value_22 = value_21._read(0)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                                value_24 = value_23 == 2
                                value_20 = value_24
                            if value_20:
                                try:
                                    value_25 = local_t2p_l1803_f4c2f3757b_15
                                    if value_25.tag != 21:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _roots.operands[0].append(value_27)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1802_17c11b5b6a_1.get()
                value_29 = value_28 + " requires that 'this' be a Boolean"
                value_30 = "Boolean.prototype." + value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_31)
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

_linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943 = False
def fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943(state, local_t2p_l1891_a5f4bf42ff_0, local_t2p_l1892_7e834fefd5_1):
    "Generated function: fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943"
    global _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943 = True
    with state._heap.frame(state, (local_t2p_l1891_a5f4bf42ff_0, local_t2p_l1892_7e834fefd5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1891_a5f4bf42ff_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("BigInt.prototype.toString")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7(state, value_5, value_6)
                local_t2p_l1893_8b144a1ce0_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1892_7e834fefd5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1894_2c10ac8920_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1894_2c10ac8920_12)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1895_7046e2934f_13 = 10.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1894_2c10ac8920_12
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 != 0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1894_2c10ac8920_12
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_20)
                        local_t2p_l1896_d8e19aa529_21 = value_21
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1896_d8e19aa529_21
                        value_24 = local_t2p_l1896_d8e19aa529_21
                        value_25 = value_23 != value_24
                        if value_25:
                            value_26 = 0.0
                        else:
                            value_27 = local_t2p_l1896_d8e19aa529_21
                            value_28 = local_t2p_l1896_d8e19aa529_21
                            if 1.0 == 0.0:
                                value_29 = float('nan')
                            else:
                                try:
                                    value_29 = math.fmod(value_28, 1.0)
                                except ValueError:
                                    value_29 = float('nan')
                            value_30 = value_27 - value_29
                            value_26 = value_30
                        local_t2p_l1895_7046e2934f_13 = value_26
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l1895_7046e2934f_13
                        value_32 = value_31 < 2.0
                        value_33 = value_32
                        if not value_32:
                            value_34 = local_t2p_l1895_7046e2934f_13
                            value_35 = value_34 > 36.0
                            value_33 = value_35
                        if value_33:
                            _stmt_stack.append([])
                            try:
                                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("toString() radix argument must be between 2 and 36")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_40)
                                _stmt_stack[-1].append(value_41)
                                _roots.operands[0].append(value_41)
                                return value_41
                            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l1895_7046e2934f_13
                value_43 = value_42 == 10.0
                if value_43:
                    try:
                        value_44 = local_t2p_l1893_8b144a1ce0_7
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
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
                value_47 = local_t2p_l1893_8b144a1ce0_7
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l1897_b3d2fb176d_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l1898_567562dcd4_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l1898_567562dcd4_51)
                    value_54 = value_53
                local_t2p_l1899_e0223ac5aa_54 = value_54
                _roots.scopes[-1].append(local_t2p_l1899_e0223ac5aa_54)
            except (_Return, _Thrown) as _stmt_error:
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
                            value_56 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_57 = _Vector([], 0)
                                            local_t2p_l1900_6b9eb2f883_57 = _roots.bind(_Cell(value_57))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_59 = _roots.keep(local_t2p_l1900_6b9eb2f883_57)
                                        value_60 = value_59
                                    local_t2p_l1901_1e9e4abafe_60 = _roots.bind(_Cell(value_60))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l1902_d8903ce474_61 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l1903_468bfb5cb5_62 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_64 = local_t2p_l1903_468bfb5cb5_62
                                                value_65 = local_t2p_l1897_b3d2fb176d_49.get()
                                                if value_65 is None:
                                                    raise PortableFault(1, None)
                                                value_66 = value_65.get()
                                                value_67 = len(value_66.cells)
                                                value_68 = int(value_67) & ((1 << 64) - 1)
                                                value_69 = float(value_68)
                                                value_70 = value_64 < value_69
                                                value_71 = value_70
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_71:
                                                break
                                            try:
                                                def value_72():
                                                    nonlocal local_t2p_l1893_8b144a1ce0_7, local_t2p_l1895_7046e2934f_13, local_t2p_l1902_d8903ce474_61, local_t2p_l1903_468bfb5cb5_62
                                                    try:
                                                        value_73 = local_t2p_l1902_d8903ce474_61
                                                        value_74 = value_73 * 10.0
                                                        value_75 = local_t2p_l1897_b3d2fb176d_49.get()
                                                        if value_75 is None:
                                                            raise PortableFault(1, None)
                                                        value_76 = value_75.get()
                                                        value_77 = local_t2p_l1903_468bfb5cb5_62
                                                        value_78 = value_77
                                                        if math.isnan(value_78):
                                                            value_78 = 0
                                                        elif math.isinf(value_78):
                                                            value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                                        else:
                                                            value_78 = int(value_78)
                                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                                        if value_79 < 0 or value_79 >= len(value_76.cells):
                                                            raise PortableFault(1, None)
                                                        value_80 = value_76.cells[value_79].get()
                                                        value_81 = value_74 + value_80
                                                        local_t2p_l1904_b6d0284e8d_81 = value_81
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_83 = local_t2p_l1904_b6d0284e8d_81
                                                        value_84 = local_t2p_l1904_b6d0284e8d_81
                                                        value_85 = local_t2p_l1895_7046e2934f_13
                                                        if value_85 == 0.0:
                                                            value_86 = float('nan')
                                                        else:
                                                            try:
                                                                value_86 = math.fmod(value_84, value_85)
                                                            except ValueError:
                                                                value_86 = float('nan')
                                                        value_87 = value_83 - value_86
                                                        value_88 = local_t2p_l1895_7046e2934f_13
                                                        if value_88 == 0.0:
                                                            value_89 = float('nan') if value_87 == 0.0 or math.isnan(value_87) else math.copysign(float('inf'), value_87 * math.copysign(1.0, value_88))
                                                        else:
                                                            value_89 = value_87 / value_88
                                                        local_t2p_l1905_5545156cf8_89 = value_89
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_91 = local_t2p_l1904_b6d0284e8d_81
                                                        value_92 = local_t2p_l1895_7046e2934f_13
                                                        if value_92 == 0.0:
                                                            value_93 = float('nan')
                                                        else:
                                                            try:
                                                                value_93 = math.fmod(value_91, value_92)
                                                            except ValueError:
                                                                value_93 = float('nan')
                                                        local_t2p_l1902_d8903ce474_61 = value_93
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l1901_1e9e4abafe_60.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = len(value_95.cells)
                                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                                        value_98 = float(value_97)
                                                        value_99 = value_98 > 0.0
                                                        value_100 = value_99
                                                        if not value_99:
                                                            value_101 = local_t2p_l1905_5545156cf8_89
                                                            value_102 = value_101 != 0.0
                                                            value_100 = value_102
                                                        if value_100:
                                                            with _roots.heap.statement_context:
                                                                value_103 = local_t2p_l1901_1e9e4abafe_60.get()
                                                                _stmt_stack[-1].append(value_103)
                                                                if value_103 is None:
                                                                    raise PortableFault(1, None)
                                                                value_104 = value_103.get()
                                                                _stmt_stack[-1].append(value_104)
                                                                value_105 = local_t2p_l1905_5545156cf8_89
                                                                value_106 = value_104.capacity
                                                                try:
                                                                    value_104.cells.append(_Cell(value_105))
                                                                    value_107 = len(value_104.cells)
                                                                    value_104.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
                                                                    if value_104.capacity != value_106:
                                                                        value_104.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_72()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_108():
                                                    nonlocal local_t2p_l1893_8b144a1ce0_7, local_t2p_l1895_7046e2934f_13, local_t2p_l1902_d8903ce474_61, local_t2p_l1903_468bfb5cb5_62
                                                    try:
                                                        value_109 = local_t2p_l1903_468bfb5cb5_62
                                                        value_110 = value_109 + 1.0
                                                        local_t2p_l1903_468bfb5cb5_62 = value_110
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_108()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l1899_e0223ac5aa_54
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l1902_d8903ce474_61
                                    value_114 = value_113 < 10.0
                                    if value_114:
                                        value_116 = local_t2p_l1902_d8903ce474_61
                                        value_117 = 48.0 + value_116
                                        value_115 = value_117
                                    else:
                                        value_118 = local_t2p_l1902_d8903ce474_61
                                        value_119 = 87.0 + value_118
                                        value_115 = value_119
                                    value_120 = value_112.capacity
                                    try:
                                        value_112.cells.append(_Cell(value_115))
                                        value_121 = len(value_112.cells)
                                        value_112.capacity = value_120 if value_121 <= value_120 else max(value_121, max(1, value_120 * 2))
                                        if value_112.capacity != value_120:
                                            value_112.owner = object()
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
                                    value_122 = local_t2p_l1901_1e9e4abafe_60.get()
                                    _stmt_stack[-1].append(value_122)
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = len(value_123.cells)
                                    value_125 = int(value_124) & ((1 << 64) - 1)
                                    value_126 = float(value_125)
                                    value_127 = value_126 == 0.0
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l1893_8b144a1ce0_7, local_t2p_l1895_7046e2934f_13, local_t2p_l1902_d8903ce474_61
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
                                        value_128()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_129 = local_t2p_l1901_1e9e4abafe_60.get()
                                    local_t2p_l1897_b3d2fb176d_49.value = value_129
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
                with _roots.heap.scope_context:
                    try:
                        value_130 = _Vector([], 0)
                        local_t2p_l1906_a90da381cf_130 = _roots.bind(_Cell(value_130))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l1906_a90da381cf_130)
                    value_133 = value_132
                local_t2p_l1907_0528553063_133 = value_133
                _roots.scopes[-1].append(local_t2p_l1907_0528553063_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l1893_8b144a1ce0_7
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_136)
                if value_137:
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l1907_0528553063_133
                        if value_138 is None:
                            raise PortableFault(1, None)
                        value_139 = value_138.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = value_139.capacity
                        try:
                            value_139.cells.append(_Cell(45.0))
                            value_141 = len(value_139.cells)
                            value_139.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                            if value_139.capacity != value_140:
                                value_139.owner = object()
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
                try:
                    value_142 = local_t2p_l1899_e0223ac5aa_54
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142.get()
                    value_144 = len(value_143.cells)
                    value_145 = int(value_144) & ((1 << 64) - 1)
                    value_146 = float(value_145)
                    value_147 = value_146 - 1.0
                    local_t2p_l1908_5cafaa0419_147 = value_147
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_149 = local_t2p_l1908_5cafaa0419_147
                            value_150 = value_149 >= 0.0
                            value_151 = value_150
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_151:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_152 = local_t2p_l1907_0528553063_133
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = local_t2p_l1899_e0223ac5aa_54
                                if value_154 is None:
                                    raise PortableFault(1, None)
                                value_155 = value_154.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l1908_5cafaa0419_147
                                value_157 = value_156
                                if math.isnan(value_157):
                                    value_157 = 0
                                elif math.isinf(value_157):
                                    value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                                else:
                                    value_157 = int(value_157)
                                value_158 = int(value_157) & ((1 << 64) - 1)
                                if value_158 < 0 or value_158 >= len(value_155.cells):
                                    raise PortableFault(1, None)
                                value_159 = value_155.cells[value_158].get()
                                value_160 = value_153.capacity
                                try:
                                    value_153.cells.append(_Cell(value_159))
                                    value_161 = len(value_153.cells)
                                    value_153.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                                    if value_153.capacity != value_160:
                                        value_153.owner = object()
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
                                value_162 = local_t2p_l1908_5cafaa0419_147
                                value_163 = value_162 - 1.0
                                local_t2p_l1908_5cafaa0419_147 = value_163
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
                value_164 = local_t2p_l1907_0528553063_133
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                _stmt_stack[-1].append(value_165)
                value_166 = 0.0
                if math.isnan(value_166):
                    value_166 = 0
                elif math.isinf(value_166):
                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                else:
                    value_166 = int(value_166)
                value_167 = int(value_166) & ((1 << 64) - 1)
                value_168 = local_t2p_l1907_0528553063_133
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _stmt_stack[-1].append(value_169)
                value_170 = len(value_169.cells)
                value_171 = int(value_170) & ((1 << 64) - 1)
                value_172 = float(value_171)
                value_173 = value_172
                if math.isnan(value_173):
                    value_173 = 0
                elif math.isinf(value_173):
                    value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                else:
                    value_173 = int(value_173)
                value_174 = int(value_173) & ((1 << 64) - 1)
                if value_167 < 0 or value_174 < value_167 or value_174 > len(value_165.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_175 = _roots.keep(bytearray())
                for value_176 in range(value_167, value_174):
                    value_177 = _roots.keep(value_165.cells[value_176].get())
                    if not (0 <= value_177 <= 65535) or int(value_177) != value_177:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_178 = int(value_177)
                    value_175.append(value_178 & 255)
                    value_175.append(value_178 >> 8)
                try:
                    value_179 = value_175.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_180 = value_179
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                _stmt_stack[-1].append(value_181)
                _roots.operands[0].append(value_181)
                return value_181
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717 = False
def fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, local_t2p_l1927_99582d3672_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_digits64_149884____3f83515717"
    global _linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717, unit_524762336638
    if not _linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        _linked_fn_t2p_rt_core_ts_digits64_149884____3f83515717 = True
    with state._heap.frame(state, (local_t2p_l1927_99582d3672_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1927_99582d3672_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, value_3)
                local_t2p_l1928_f233828936_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l1928_f233828936_4
                value_7 = value_6 + 63.0
                value_8 = local_t2p_l1928_f233828936_4
                value_9 = value_8 + 63.0
                if 64.0 == 0.0:
                    value_10 = float('nan')
                else:
                    try:
                        value_10 = math.fmod(value_9, 64.0)
                    except ValueError:
                        value_10 = float('nan')
                value_11 = value_7 - value_10
                if 64.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 64.0))
                else:
                    value_12 = value_11 / 64.0
                return value_12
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

_linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97 = False
def fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97(state, local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1):
    "Generated function: fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97"
    global _linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsExponentiate_157871____8149450e97 = True
    with state._heap.frame(state, (local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1995_68253e7ea1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1997_acde40acd6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1997_acde40acd6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1996_356c446084_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1998_b44d98d499_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1998_b44d98d499_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1997_acde40acd6_6
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 8
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l1998_b44d98d499_11
                    value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                    value_19 = value_18 == 8
                    value_16 = value_19
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("Exp")
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1997_acde40acd6_6
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1998_b44d98d499_11
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, value_20, value_23, value_26)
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
                value_28 = local_t2p_l1997_acde40acd6_6
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_30)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1998_b44d98d499_11
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_35)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_power_385957____87d4206a12(state, value_32, value_37)
                value_39 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
                _stmt_stack[-1].append(value_40)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398 = False
def fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398(state, local_t2p_l2126_883c1cfee5_0, local_t2p_l2127_9e69c2e225_1):
    "Generated function: fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398"
    global _linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398 = True
    with state._heap.frame(state, (local_t2p_l2126_883c1cfee5_0, local_t2p_l2127_9e69c2e225_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2126_883c1cfee5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("endsWith")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2128_b9cd7f34da_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2128_b9cd7f34da_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2127_9e69c2e225_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("endsWith")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, value_13, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2127_9e69c2e225_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2129_037c0c526d_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2129_037c0c526d_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2127_9e69c2e225_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2130_58ab0aff0d_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2130_58ab0aff0d_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2130_58ab0aff0d_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    value_30 = local_t2p_l2128_b9cd7f34da_7
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = float(value_33)
                    value_29 = value_34
                else:
                    value_35 = local_t2p_l2130_58ab0aff0d_24
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_37)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(0.0)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l2128_b9cd7f34da_7
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = len(value_42.cells)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = float(value_44)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_39, value_40, value_46)
                    value_29 = value_47
                local_t2p_l2131_81d0144348_47 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l2128_b9cd7f34da_7
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2129_037c0c526d_19
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2131_81d0144348_47
                value_54 = local_t2p_l2129_037c0c526d_19
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = len(value_55.cells)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = float(value_57)
                value_59 = value_53 - value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_50, value_52, value_60)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, local_t2p_l2150_67249b4711_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d"
    with state._heap.frame(state, (local_t2p_l2150_67249b4711_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2150_67249b4711_0.get()
                value_3 = value_2 == 32.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l2150_67249b4711_0.get()
                    value_6 = value_5 >= 9.0
                    value_7 = value_6
                    if value_6:
                        value_8 = local_t2p_l2150_67249b4711_0.get()
                        value_9 = value_8 <= 13.0
                        value_7 = value_9
                    value_4 = value_7
                value_10 = value_4
                if not value_4:
                    value_11 = local_t2p_l2150_67249b4711_0.get()
                    value_12 = value_11 == 160.0
                    value_10 = value_12
                value_13 = value_10
                if not value_10:
                    value_14 = local_t2p_l2150_67249b4711_0.get()
                    value_15 = value_14 == 65279.0
                    value_13 = value_15
                if value_13:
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
                value_16 = local_t2p_l2150_67249b4711_0.get()
                value_17 = value_16 < 5760.0
                if value_17:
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
                value_18 = local_t2p_l2150_67249b4711_0.get()
                value_19 = value_18 == 5760.0
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l2150_67249b4711_0.get()
                    value_22 = value_21 >= 8192.0
                    value_23 = value_22
                    if value_22:
                        value_24 = local_t2p_l2150_67249b4711_0.get()
                        value_25 = value_24 <= 8202.0
                        value_23 = value_25
                    value_20 = value_23
                value_26 = value_20
                if not value_20:
                    value_27 = local_t2p_l2150_67249b4711_0.get()
                    value_28 = value_27 == 8232.0
                    value_26 = value_28
                value_29 = value_26
                if not value_26:
                    value_30 = local_t2p_l2150_67249b4711_0.get()
                    value_31 = value_30 == 8233.0
                    value_29 = value_31
                value_32 = value_29
                if not value_29:
                    value_33 = local_t2p_l2150_67249b4711_0.get()
                    value_34 = value_33 == 8239.0
                    value_32 = value_34
                value_35 = value_32
                if not value_32:
                    value_36 = local_t2p_l2150_67249b4711_0.get()
                    value_37 = value_36 == 8287.0
                    value_35 = value_37
                value_38 = value_35
                if not value_35:
                    value_39 = local_t2p_l2150_67249b4711_0.get()
                    value_40 = value_39 == 12288.0
                    value_38 = value_40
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

_linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10 = False
def fn_t2p_rt_core_ts_padUnits_171757____6931cfff10(state, local_t2p_l2164_d42d538b08_0, local_t2p_l2165_2db45e4e8b_1, local_t2p_l2166_d0676de4a1_2, local_t2p_l2167_87c3888e67_3):
    "Generated function: fn_t2p_rt_core_ts_padUnits_171757____6931cfff10"
    global _linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_padUnits_171757____6931cfff10 = True
    with state._heap.frame(state, (local_t2p_l2164_d42d538b08_0, local_t2p_l2165_2db45e4e8b_1, local_t2p_l2166_d0676de4a1_2, local_t2p_l2167_87c3888e67_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2164_d42d538b08_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2166_d0676de4a1_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_7, value_9)
                local_t2p_l2168_ed4a0afd03_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = local_t2p_l2168_ed4a0afd03_10
                        value_13 = value_12.encode('utf-16-le')
                        def value_14(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_15 = value_14(value_13)
                        local_t2p_l2169_c902aa9eac_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l2169_c902aa9eac_15)
                    value_18 = value_17
                local_t2p_l2170_7df8a7419c_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2170_7df8a7419c_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2165_2db45e4e8b_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_24)
                local_t2p_l2171_ce8cce2c40_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2171_ce8cce2c40_25
                value_28 = local_t2p_l2170_7df8a7419c_18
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
                        value_34 = local_t2p_l2168_ed4a0afd03_10
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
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
                value_37 = local_t2p_l2165_2db45e4e8b_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l2172_eb77ed1e84_40 = value_40
                _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l2172_eb77ed1e84_40
                value_43 = _storage._read_tag_722c8d56560652(value_42, _roots.operands[-1])
                value_44 = value_43 == 0
                if value_44:
                    with _roots.heap.scope_context:
                        try:
                            value_46 = _Cell(32.0)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l2173_c718be7f16_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l2173_c718be7f16_47)
                        value_50 = value_49
                    value_45 = value_50
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l2172_eb77ed1e84_40
                            value_52 = _storage._copy_722c8d56560652(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_53)
                            value_55 = value_54.encode('utf-16-le')
                            def value_56(raw):
                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                            value_57 = _roots.keep(value_56(value_55))
                            local_t2p_l2174_e12d54565e_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l2174_e12d54565e_57)
                        value_60 = value_59
                    value_45 = value_60
                local_t2p_l2175_b072bcca05_60 = value_45
                _roots.scopes[-1].append(local_t2p_l2175_b072bcca05_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l2175_b072bcca05_60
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
                        value_68 = local_t2p_l2168_ed4a0afd03_10
                        value_69 = value_68
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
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
                value_71 = local_t2p_l2171_ce8cce2c40_25
                value_72 = value_71 > 536870888.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("Invalid string length")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_77)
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
                        local_t2p_l2176_62e1e9d264_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l2176_62e1e9d264_79)
                    value_82 = value_81
                local_t2p_l2177_1529e6bfb8_82 = value_82
                _roots.scopes[-1].append(local_t2p_l2177_1529e6bfb8_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l2171_ce8cce2c40_25
                value_85 = local_t2p_l2170_7df8a7419c_18
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                value_87 = len(value_86.cells)
                value_88 = int(value_87) & ((1 << 64) - 1)
                value_89 = float(value_88)
                value_90 = value_84 - value_89
                local_t2p_l2178_38b58ab1e0_90 = value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = local_t2p_l2167_87c3888e67_3.get()
                value_93 = not (value_92)
                if value_93:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2179_f924bfa8a1_93 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_95 = local_t2p_l2179_f924bfa8a1_93
                                    value_96 = local_t2p_l2170_7df8a7419c_18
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
                                        value_103 = local_t2p_l2177_1529e6bfb8_82
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l2170_7df8a7419c_18
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l2179_f924bfa8a1_93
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
                                        value_113 = local_t2p_l2179_f924bfa8a1_93
                                        value_114 = value_113 + 1.0
                                        local_t2p_l2179_f924bfa8a1_93 = value_114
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
                    local_t2p_l2180_de97ee5f90_114 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_116 = local_t2p_l2180_de97ee5f90_114
                            value_117 = local_t2p_l2178_38b58ab1e0_90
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
                                value_120 = local_t2p_l2177_1529e6bfb8_82
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l2175_b072bcca05_60
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l2180_de97ee5f90_114
                                value_125 = local_t2p_l2175_b072bcca05_60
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
                                value_136 = local_t2p_l2180_de97ee5f90_114
                                value_137 = value_136 + 1.0
                                local_t2p_l2180_de97ee5f90_114 = value_137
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
                value_138 = local_t2p_l2167_87c3888e67_3.get()
                if value_138:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2181_74553be107_138 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_140 = local_t2p_l2181_74553be107_138
                                    value_141 = local_t2p_l2170_7df8a7419c_18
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
                                        value_148 = local_t2p_l2177_1529e6bfb8_82
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148.get()
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l2170_7df8a7419c_18
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = local_t2p_l2181_74553be107_138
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
                                        value_158 = local_t2p_l2181_74553be107_138
                                        value_159 = value_158 + 1.0
                                        local_t2p_l2181_74553be107_138 = value_159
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
                value_160 = local_t2p_l2177_1529e6bfb8_82
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(0.0)
                _stmt_stack[-1].append(value_162)
                value_163 = local_t2p_l2177_1529e6bfb8_82
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _stmt_stack[-1].append(value_164)
                value_165 = len(value_164.cells)
                value_166 = int(value_165) & ((1 << 64) - 1)
                value_167 = float(value_166)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_161, value_162, value_168)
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

def fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63(state, local_t2p_l2337_9ad04fbb3f_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63"
    with state._heap.frame(state, (local_t2p_l2337_9ad04fbb3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_3 = value_2 < 384.0
                if value_3:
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
                value_4 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_5 = value_4 <= 687.0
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
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_7 = value_6 == 837.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_10 = value_9 >= 880.0
                    value_11 = value_10
                    if value_10:
                        value_12 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_13 = value_12 <= 901.0
                        value_11 = value_13
                    value_14 = value_11
                    if value_11:
                        value_15 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_16 = value_15 != 885.0
                        value_14 = value_16
                    value_17 = value_14
                    if value_14:
                        value_18 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_19 = value_18 != 894.0
                        value_17 = value_19
                    value_20 = value_17
                    if value_17:
                        value_21 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_22 = value_21 != 900.0
                        value_20 = value_22
                    value_23 = value_20
                    if value_20:
                        value_24 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_25 = value_24 != 901.0
                        value_23 = value_25
                    value_8 = value_23
                if value_8:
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
                value_26 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_27 = value_26 >= 975.0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_30 = value_29 <= 1023.0
                    value_28 = value_30
                if value_28:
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
                value_31 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_32 = value_31 >= 1328.0
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_35 = value_34 <= 1423.0
                    value_33 = value_35
                if value_33:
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
                value_36 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_37 = value_36 >= 4256.0
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_40 = value_39 <= 4351.0
                    value_38 = value_40
                if value_38:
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
                value_41 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_42 = value_41 >= 5024.0
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_45 = value_44 <= 5117.0
                    value_43 = value_45
                if value_43:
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
                value_46 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_47 = value_46 >= 7296.0
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_50 = value_49 <= 7359.0
                    value_48 = value_50
                if value_48:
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
                value_51 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_52 = value_51 >= 7424.0
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_55 = value_54 <= 8191.0
                    value_53 = value_55
                if value_53:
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
                value_56 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_57 = value_56 >= 8486.0
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_60 = value_59 <= 8580.0
                    value_58 = value_60
                value_61 = value_58
                if value_58:
                    value_62 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_63 = value_62 <= 8499.0
                    value_64 = value_63
                    if not value_63:
                        value_65 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_66 = value_65 == 8526.0
                        value_64 = value_66
                    value_67 = value_64
                    if not value_64:
                        value_68 = local_t2p_l2337_9ad04fbb3f_0.get()
                        value_69 = value_68 >= 8544.0
                        value_67 = value_69
                    value_61 = value_67
                if value_61:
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
                value_70 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_71 = value_70 >= 9398.0
                value_72 = value_71
                if value_71:
                    value_73 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_74 = value_73 <= 9449.0
                    value_72 = value_74
                if value_72:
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
                value_75 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_76 = value_75 >= 11264.0
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_79 = value_78 <= 11567.0
                    value_77 = value_79
                if value_77:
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
                value_80 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_81 = value_80 >= 42560.0
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_84 = value_83 <= 42655.0
                    value_82 = value_84
                if value_82:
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
                value_85 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_86 = value_85 >= 42786.0
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_89 = value_88 <= 43007.0
                    value_87 = value_89
                if value_87:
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
                value_90 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_91 = value_90 >= 43824.0
                value_92 = value_91
                if value_91:
                    value_93 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_94 = value_93 <= 43967.0
                    value_92 = value_94
                if value_92:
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
                value_95 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_96 = value_95 >= 64256.0
                value_97 = value_96
                if value_96:
                    value_98 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_99 = value_98 <= 64279.0
                    value_97 = value_99
                if value_97:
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
                value_100 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_101 = value_100 >= 66560.0
                value_102 = value_101
                if value_101:
                    value_103 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_104 = value_103 <= 66815.0
                    value_102 = value_104
                if value_102:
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
                value_105 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_106 = value_105 >= 66928.0
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_109 = value_108 <= 67007.0
                    value_107 = value_109
                if value_107:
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
                value_110 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_111 = value_110 >= 68736.0
                value_112 = value_111
                if value_111:
                    value_113 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_114 = value_113 <= 68863.0
                    value_112 = value_114
                if value_112:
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
                value_115 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_116 = value_115 >= 71840.0
                value_117 = value_116
                if value_116:
                    value_118 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_119 = value_118 <= 71903.0
                    value_117 = value_119
                if value_117:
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
                value_120 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_121 = value_120 >= 93760.0
                value_122 = value_121
                if value_121:
                    value_123 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_124 = value_123 <= 93823.0
                    value_122 = value_124
                if value_122:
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
                value_125 = local_t2p_l2337_9ad04fbb3f_0.get()
                value_126 = value_125 >= 125184.0
                value_127 = value_126
                if value_126:
                    value_128 = local_t2p_l2337_9ad04fbb3f_0.get()
                    value_129 = value_128 <= 125259.0
                    value_127 = value_129
                return value_127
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

_linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1 = False
def fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1(state, local_t2p_l2407_7f7a6a023f_0, local_t2p_l2408_d4fd08d81c_1):
    "Generated function: fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1"
    global _linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1, unit_4d89f1d7a209, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1 = True
    with state._heap.frame(state, (local_t2p_l2407_7f7a6a023f_0, local_t2p_l2408_d4fd08d81c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2409_3809eed3a7_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2409_3809eed3a7_3)
                    value_6 = value_5
                local_t2p_l2410_073e2042a6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2410_073e2042a6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2411_6b69dab564_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l2411_6b69dab564_7
                            value_10 = local_t2p_l2408_d4fd08d81c_1.get()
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
                                value_17 = local_t2p_l2410_073e2042a6_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l2408_d4fd08d81c_1.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l2411_6b69dab564_7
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
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_26)
                                if 65536.0 == 0.0:
                                    value_28 = float('nan')
                                else:
                                    try:
                                        value_28 = math.fmod(value_27, 65536.0)
                                    except ValueError:
                                        value_28 = float('nan')
                                value_29 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_28))
                                    value_30 = len(value_18.cells)
                                    value_18.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                                    if value_18.capacity != value_29:
                                        value_18.owner = object()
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
                                value_31 = local_t2p_l2411_6b69dab564_7
                                value_32 = value_31 + 1.0
                                local_t2p_l2411_6b69dab564_7 = value_32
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
                value_33 = local_t2p_l2410_073e2042a6_6
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2410_073e2042a6_6
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_34, value_35, value_41)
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

def fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, local_t2p_l2485_7e5f9709db_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534"
    with state._heap.frame(state, (local_t2p_l2485_7e5f9709db_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2485_7e5f9709db_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l2485_7e5f9709db_0.get()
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
                    value_11 = value_10 == 3
                    value_5 = value_11
                if value_5:
                    try:
                        value_12 = None
                        try:
                            value_14 = local_t2p_l2485_7e5f9709db_0.get()
                            if value_14.tag != 7:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                            if value_17.tag != 3:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(2)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_13 = value_19
                        except PortableFault as value_20:
                            value_12 = value_20
                            value_13 = None
                        if value_12 is not None:
                            raise value_12
                        value_13._cell(1).value = False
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

def fn_t2p_rt_core_ts_sortPower_227664____e7c1627241(state, local_t2p_l2818_1ece93c328_0, local_t2p_l2819_d2f4277c5f_1, local_t2p_l2820_10ff7550bc_2, local_t2p_l2821_4a8e970189_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortPower_227664____e7c1627241"
    with state._heap.frame(state, (local_t2p_l2818_1ece93c328_0, local_t2p_l2819_d2f4277c5f_1, local_t2p_l2820_10ff7550bc_2, local_t2p_l2821_4a8e970189_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l2818_1ece93c328_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                local_t2p_l2822_87e959a3f5_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2823_0fa3890b04_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l2819_d2f4277c5f_1.get()
                value_11 = 2.0 * value_10
                value_12 = local_t2p_l2820_10ff7550bc_2.get()
                value_13 = value_11 + value_12
                local_t2p_l2824_d54d396d1b_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2824_d54d396d1b_13
                value_16 = local_t2p_l2820_10ff7550bc_2.get()
                value_17 = value_15 + value_16
                value_18 = local_t2p_l2821_4a8e970189_3.get()
                value_19 = value_17 + value_18
                local_t2p_l2825_7f01bf7a72_19 = value_19
            finally:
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
                            value_21 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l2823_0fa3890b04_8
                                value_23 = value_22 + 1.0
                                local_t2p_l2823_0fa3890b04_8 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l2824_d54d396d1b_13
                                value_25 = local_t2p_l2822_87e959a3f5_7
                                value_26 = value_24 >= value_25
                                if value_26:
                                    try:
                                        value_27 = local_t2p_l2824_d54d396d1b_13
                                        value_28 = local_t2p_l2822_87e959a3f5_7
                                        value_29 = value_27 - value_28
                                        local_t2p_l2824_d54d396d1b_13 = value_29
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_30 = local_t2p_l2825_7f01bf7a72_19
                                        value_31 = local_t2p_l2822_87e959a3f5_7
                                        value_32 = value_30 - value_31
                                        local_t2p_l2825_7f01bf7a72_19 = value_32
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l2825_7f01bf7a72_19
                                        value_34 = local_t2p_l2822_87e959a3f5_7
                                        value_35 = value_33 >= value_34
                                        if value_35:
                                            def value_36():
                                                nonlocal local_t2p_l2822_87e959a3f5_7, local_t2p_l2823_0fa3890b04_8, local_t2p_l2824_d54d396d1b_13, local_t2p_l2825_7f01bf7a72_19
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_36()
                                        else:
                                            pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_37 = local_t2p_l2824_d54d396d1b_13
                                value_38 = value_37 * 2.0
                                local_t2p_l2824_d54d396d1b_13 = value_38
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_39 = local_t2p_l2825_7f01bf7a72_19
                                value_40 = value_39 * 2.0
                                local_t2p_l2825_7f01bf7a72_19 = value_40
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l2823_0fa3890b04_8
                return value_41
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

_linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955 = False
def fn_t2p_rt_core_ts_arraySort_229668____5298785955(state, local_t2p_l2846_5d05969dbe_0, local_t2p_l2847_1a874daf27_1):
    "Generated function: fn_t2p_rt_core_ts_arraySort_229668____5298785955"
    global _linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arraySort_229668____5298785955 = True
    with state._heap.frame(state, (local_t2p_l2846_5d05969dbe_0, local_t2p_l2847_1a874daf27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2847_1a874daf27_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2848_528ff7f745_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2848_528ff7f745_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2848_528ff7f745_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                state._heap.poll()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2846_5d05969dbe_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_18], 1))
                        local_t2p_l2849_08d6962231_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l2849_08d6962231_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_13, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2850_d0c9530586_24 = _roots.bind(_Cell(value_24))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2850_d0c9530586_24.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_28)
                local_t2p_l2851_bdb525e834_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l2851_bdb525e834_29
                value_32 = value_31 < 2.0
                if value_32:
                    try:
                        value_33 = local_t2p_l2850_d0c9530586_24.get()
                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                        _roots.operands[0].append(value_34)
                        return value_34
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
                        value_35 = _Vector([], 0)
                        local_t2p_l2852_530140f03a_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l2852_530140f03a_35)
                    value_38 = value_37
                local_t2p_l2853_07ca7b0b3b_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2854_057b14c808_39 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2855_6f52219a3d_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_42 = local_t2p_l2855_6f52219a3d_40
                            value_43 = local_t2p_l2851_bdb525e834_29
                            value_44 = value_42 < value_43
                            value_45 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = local_t2p_l2855_6f52219a3d_40
                                            local_t2p_l2856_5d0ed34e59_46 = value_46
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_48 = local_t2p_l2856_5d0ed34e59_46
                                        value_49 = value_48 == 0.0
                                        if value_49:
                                            value_50 = "0"
                                        else:
                                            value_51 = local_t2p_l2856_5d0ed34e59_46
                                            value_52 = _roots.keep(_t2p_float_text(value_51, 64, "Decimal"))
                                            value_50 = value_52
                                        value_53 = _roots.keep(value_50)
                                    value_54 = "" + value_53
                                    value_55 = value_54
                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                                    _stmt_stack[-1].append(value_56)
                                    state._heap.poll()
                                    local_t2p_l2857_f78e45654b_56 = _roots.bind(_Cell(value_56))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_58 = local_t2p_l2850_d0c9530586_24.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l2857_f78e45654b_56.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _storage._copy_722c8d56560652(value_61, False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_60, value_63)
                                    if value_64:
                                        def value_65():
                                            nonlocal local_t2p_l2851_bdb525e834_29, local_t2p_l2854_057b14c808_39, local_t2p_l2855_6f52219a3d_40
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_66 = local_t2p_l2850_d0c9530586_24.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = _Cell(value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = local_t2p_l2857_f78e45654b_56.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    local_t2p_l2858_a5ea0523f1_72 = value_72
                                                    _roots.scopes[-1].append(local_t2p_l2858_a5ea0523f1_72)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_74 = local_t2p_l2858_a5ea0523f1_72
                                                    value_75 = _storage._read_tag_722c8d56560652(value_74, _roots.operands[-1])
                                                    value_76 = value_75 == 0
                                                    if value_76:
                                                        try:
                                                            value_77 = local_t2p_l2854_057b14c808_39
                                                            value_78 = value_77 + 1.0
                                                            local_t2p_l2854_057b14c808_39 = value_78
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_79 = local_t2p_l2853_07ca7b0b3b_38.get()
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = local_t2p_l2858_a5ea0523f1_72
                                                            value_82 = _storage._copy_722c8d56560652(value_81, False)
                                                            _stmt_stack[-1].append(value_82)
                                                            value_83 = value_80.capacity
                                                            try:
                                                                value_80.cells.append(_Cell(value_82))
                                                                value_84 = len(value_80.cells)
                                                                value_80.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                                                                if value_80.capacity != value_83:
                                                                    value_80.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                        value_65()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_85 = local_t2p_l2855_6f52219a3d_40
                                value_86 = value_85 + 1.0
                                local_t2p_l2855_6f52219a3d_40 = value_86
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
                value_87 = local_t2p_l2853_07ca7b0b3b_38.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l2848_528ff7f745_6
                value_90 = _storage._copy_722c8d56560652(value_89, False)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortWork_228014____a0c8607360(state, value_88, value_91)
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l2853_07ca7b0b3b_38.get()
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                value_95 = len(value_94.cells)
                value_96 = int(value_95) & ((1 << 64) - 1)
                value_97 = float(value_96)
                local_t2p_l2859_3c82ec4b61_97 = value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2860_cccc1bde53_98 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_100 = local_t2p_l2860_cccc1bde53_98
                            value_101 = local_t2p_l2859_3c82ec4b61_97
                            value_102 = value_100 < value_101
                            value_103 = value_102
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_103:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l2850_d0c9530586_24.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = _storage._copy_722c8d56560652(value_104, False)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = local_t2p_l2860_cccc1bde53_98
                                        local_t2p_l2861_b70f6fbd49_107 = value_107
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_109 = local_t2p_l2861_b70f6fbd49_107
                                    value_110 = value_109 == 0.0
                                    if value_110:
                                        value_111 = "0"
                                    else:
                                        value_112 = local_t2p_l2861_b70f6fbd49_107
                                        value_113 = _roots.keep(_t2p_float_text(value_112, 64, "Decimal"))
                                        value_111 = value_113
                                    value_114 = _roots.keep(value_111)
                                value_115 = "" + value_114
                                value_116 = value_115
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                state._heap.poll()
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l2853_07ca7b0b3b_38.get()
                                _stmt_stack[-1].append(value_119)
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l2860_cccc1bde53_98
                                value_122 = value_121
                                if math.isnan(value_122):
                                    value_122 = 0
                                elif math.isinf(value_122):
                                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                else:
                                    value_122 = int(value_122)
                                value_123 = int(value_122) & ((1 << 64) - 1)
                                if value_123 < 0 or value_123 >= len(value_120.cells):
                                    raise PortableFault(1, None)
                                value_124 = value_120.cells[value_123].get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _storage._copy_722c8d56560652(value_124, False)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(True)
                                _stmt_stack[-1].append(value_127)
                                value_128 = fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_106, value_118, value_126, value_127)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_129 = local_t2p_l2860_cccc1bde53_98
                                value_130 = value_129 + 1.0
                                local_t2p_l2860_cccc1bde53_98 = value_130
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
                try:
                    value_131 = local_t2p_l2859_3c82ec4b61_97
                    local_t2p_l2862_12b3516db0_131 = value_131
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_133 = local_t2p_l2862_12b3516db0_131
                            value_134 = local_t2p_l2859_3c82ec4b61_97
                            value_135 = local_t2p_l2854_057b14c808_39
                            value_136 = value_134 + value_135
                            value_137 = value_133 < value_136
                            value_138 = value_137
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_138:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_139 = local_t2p_l2850_d0c9530586_24.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _storage._copy_722c8d56560652(value_139, False)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                with _roots.heap.scope_context:
                                    try:
                                        value_142 = local_t2p_l2862_12b3516db0_131
                                        local_t2p_l2863_f6417a77c1_142 = value_142
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_144 = local_t2p_l2863_f6417a77c1_142
                                    value_145 = value_144 == 0.0
                                    if value_145:
                                        value_146 = "0"
                                    else:
                                        value_147 = local_t2p_l2863_f6417a77c1_142
                                        value_148 = _roots.keep(_t2p_float_text(value_147, 64, "Decimal"))
                                        value_146 = value_148
                                    value_149 = _roots.keep(value_146)
                                value_150 = "" + value_149
                                value_151 = value_150
                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                _stmt_stack[-1].append(value_152)
                                state._heap.poll()
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_154)
                                state._heap.poll()
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(True)
                                _stmt_stack[-1].append(value_156)
                                value_157 = fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_141, value_153, value_155, value_156)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_158 = local_t2p_l2862_12b3516db0_131
                                value_159 = value_158 + 1.0
                                local_t2p_l2862_12b3516db0_131 = value_159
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
                try:
                    value_160 = local_t2p_l2859_3c82ec4b61_97
                    value_161 = local_t2p_l2854_057b14c808_39
                    value_162 = value_160 + value_161
                    local_t2p_l2864_eb82e885b4_162 = value_162
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_164 = local_t2p_l2864_eb82e885b4_162
                            value_165 = local_t2p_l2851_bdb525e834_29
                            value_166 = value_164 < value_165
                            value_167 = value_166
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_167:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_168 = local_t2p_l2850_d0c9530586_24.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = _storage._copy_722c8d56560652(value_168, False)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                with _roots.heap.scope_context:
                                    try:
                                        value_171 = local_t2p_l2864_eb82e885b4_162
                                        local_t2p_l2865_2f44a2d4a9_171 = value_171
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_173 = local_t2p_l2865_2f44a2d4a9_171
                                    value_174 = value_173 == 0.0
                                    if value_174:
                                        value_175 = "0"
                                    else:
                                        value_176 = local_t2p_l2865_2f44a2d4a9_171
                                        value_177 = _roots.keep(_t2p_float_text(value_176, 64, "Decimal"))
                                        value_175 = value_177
                                    value_178 = _roots.keep(value_175)
                                value_179 = "" + value_178
                                value_180 = value_179
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                                _stmt_stack[-1].append(value_181)
                                state._heap.poll()
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(True)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_170, value_182, value_183)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_185 = local_t2p_l2864_eb82e885b4_162
                                value_186 = value_185 + 1.0
                                local_t2p_l2864_eb82e885b4_162 = value_186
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
                value_187 = local_t2p_l2850_d0c9530586_24.get()
                value_188 = _storage._copy_722c8d56560652(value_187, False)
                _roots.operands[0].append(value_188)
                return value_188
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

_linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b = False
def fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, local_t2p_l2888_dbea72fed7_0, local_t2p_l2889_9fbe72d862_1):
    "Generated function: fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b"
    global _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b = True
    with state._heap.frame(state, (local_t2p_l2888_dbea72fed7_0, local_t2p_l2889_9fbe72d862_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = "[object Undefined]"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        _stmt_stack[-1].append(value_7)
                        state._heap.poll()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = "[object Null]"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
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
            try:
                local_t2p_l2890_a92042bd63_12 = "Object"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 4
                if value_16:
                    try:
                        local_t2p_l2890_a92042bd63_12 = "String"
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
                value_17 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 3
                if value_19:
                    try:
                        local_t2p_l2890_a92042bd63_12 = "Number"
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
                value_20 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 == 2
                if value_22:
                    try:
                        local_t2p_l2890_a92042bd63_12 = "Boolean"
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
                value_23 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_25)
                if value_26:
                    try:
                        local_t2p_l2890_a92042bd63_12 = "Array"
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
                value_27 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 == 7
                if value_29:
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2888_dbea72fed7_0.get()
                            if value_30.tag != 7:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                            value_34 = _storage._copy_bd2038ed2e069f(value_33, False)
                            local_t2p_l2891_dcab88f2e5_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l2891_dcab88f2e5_34)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l2888_dbea72fed7_0.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _storage._copy_722c8d56560652(value_36, False)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_38)
                            if value_39:
                                try:
                                    local_t2p_l2890_a92042bd63_12 = "Function"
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
                            value_40 = local_t2p_l2891_dcab88f2e5_34
                            value_41 = _storage._read_tag_bd2038ed2e069f(value_40, _roots.operands[-1])
                            value_42 = value_41 == 22
                            if value_42:
                                try:
                                    local_t2p_l2890_a92042bd63_12 = "RegExp"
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
                            value_43 = local_t2p_l2891_dcab88f2e5_34
                            value_44 = _storage._read_tag_bd2038ed2e069f(value_43, _roots.operands[-1])
                            value_45 = value_44 == 2
                            if value_45:
                                try:
                                    local_t2p_l2890_a92042bd63_12 = "Date"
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
                            value_46 = local_t2p_l2891_dcab88f2e5_34
                            value_47 = _storage._read_tag_bd2038ed2e069f(value_46, _roots.operands[-1])
                            value_48 = value_47 == 12
                            value_49 = value_48
                            if not value_48:
                                value_50 = local_t2p_l2891_dcab88f2e5_34
                                value_51 = _storage._read_tag_bd2038ed2e069f(value_50, _roots.operands[-1])
                                value_52 = value_51 == 32
                                value_53 = value_52
                                if value_52:
                                    value_54 = local_t2p_l2888_dbea72fed7_0.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54.tag != 7:
                                        raise PortableFault(1, None)
                                    value_55 = value_54._read(0)
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = (value_56._fields[8].get() if value_56._addressed & (1 << 8) else value_56._fields[8])
                                    value_58 = value_57 == "Error"
                                    value_53 = value_58
                                value_49 = value_53
                            if value_49:
                                try:
                                    local_t2p_l2890_a92042bd63_12 = "Error"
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
                            value_59 = local_t2p_l2891_dcab88f2e5_34
                            value_60 = _storage._read_tag_bd2038ed2e069f(value_59, _roots.operands[-1])
                            value_61 = value_60 == 31
                            if value_61:
                                try:
                                    local_t2p_l2890_a92042bd63_12 = "Arguments"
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
                            value_62 = local_t2p_l2891_dcab88f2e5_34
                            value_63 = _storage._read_tag_bd2038ed2e069f(value_62, _roots.operands[-1])
                            value_64 = value_63 == 21
                            if value_64:
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l2891_dcab88f2e5_34
                                    if value_65.tag != 21:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _storage._read_tag_722c8d56560652(value_66, _roots.operands[-1])
                                    value_68 = value_67 == 4
                                    if value_68:
                                        def value_69():
                                            nonlocal local_t2p_l2890_a92042bd63_12
                                            try:
                                                local_t2p_l2890_a92042bd63_12 = "String"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_69()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l2891_dcab88f2e5_34
                                    if value_70.tag != 21:
                                        raise PortableFault(1, None)
                                    value_71 = value_70._read(0)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _storage._read_tag_722c8d56560652(value_71, _roots.operands[-1])
                                    value_73 = value_72 == 3
                                    if value_73:
                                        def value_74():
                                            nonlocal local_t2p_l2890_a92042bd63_12
                                            try:
                                                local_t2p_l2890_a92042bd63_12 = "Number"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_74()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l2891_dcab88f2e5_34
                                    if value_75.tag != 21:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _storage._read_tag_722c8d56560652(value_76, _roots.operands[-1])
                                    value_78 = value_77 == 2
                                    if value_78:
                                        def value_79():
                                            nonlocal local_t2p_l2890_a92042bd63_12
                                            try:
                                                local_t2p_l2890_a92042bd63_12 = "Boolean"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_79()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l2888_dbea72fed7_0.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _storage._copy_722c8d56560652(value_80, False)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_83)
                value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_85)
                _stmt_stack[-1].append(value_86)
                local_t2p_l2892_29ce2b5977_86 = value_86
                _roots.scopes[-1].append(local_t2p_l2892_29ce2b5977_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l2892_29ce2b5977_86
                value_89 = _storage._read_tag_722c8d56560652(value_88, _roots.operands[-1])
                value_90 = value_89 == 4
                if value_90:
                    try:
                        value_91 = local_t2p_l2892_29ce2b5977_86
                        if value_91.tag != 4:
                            raise PortableFault(1, None)
                        value_92 = value_91._read(0)
                        local_t2p_l2890_a92042bd63_12 = value_92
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
                value_93 = local_t2p_l2890_a92042bd63_12
                value_94 = "[object " + value_93
                value_95 = value_94 + "]"
                value_96 = value_95
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                _stmt_stack[-1].append(value_97)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4 = False
def fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, local_t2p_l2957_432cc1fd51_0, local_t2p_l2958_1aef39de95_1, local_t2p_l2959_8b3942af24_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4"
    global _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4 = True
    with state._heap.frame(state, (local_t2p_l2957_432cc1fd51_0, local_t2p_l2958_1aef39de95_1, local_t2p_l2959_8b3942af24_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2957_432cc1fd51_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    try:
                        value_7 = local_t2p_l2959_8b3942af24_2.get()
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
                value_8 = local_t2p_l2957_432cc1fd51_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("configurable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13)
                if value_14:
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
                value_15 = local_t2p_l2958_1aef39de95_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("configurable")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_17, value_18)
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l2958_1aef39de95_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell("configurable")
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26)
                    value_20 = value_27
                if value_20:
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
                value_28 = local_t2p_l2958_1aef39de95_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("enumerable")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_30, value_31)
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l2958_1aef39de95_1.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39)
                    value_41 = local_t2p_l2957_432cc1fd51_0.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = _storage._copy_722c8d56560652(value_41, False)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46)
                    value_48 = value_40 != value_47
                    value_33 = value_48
                if value_33:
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
                value_49 = local_t2p_l2957_432cc1fd51_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("get")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_51, value_52)
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l2957_432cc1fd51_0.get()
                    _stmt_stack[-1].append(value_55)
                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell("set")
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_57, value_58)
                    value_54 = value_59
                local_t2p_l2960_92b5eae8dd_59 = value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l2958_1aef39de95_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("get")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_63, value_64)
                value_66 = value_65
                if not value_65:
                    value_67 = local_t2p_l2958_1aef39de95_1.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _storage._copy_722c8d56560652(value_67, False)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell("set")
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_69, value_70)
                    value_66 = value_71
                local_t2p_l2961_d12fe6e4bb_71 = value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l2958_1aef39de95_1.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _storage._copy_722c8d56560652(value_73, False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("value")
                _stmt_stack[-1].append(value_76)
                value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_75, value_76)
                value_78 = value_77
                if not value_77:
                    value_79 = local_t2p_l2958_1aef39de95_1.get()
                    _stmt_stack[-1].append(value_79)
                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell("writable")
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_81, value_82)
                    value_78 = value_83
                local_t2p_l2962_c6d30f3e06_83 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2961_d12fe6e4bb_71
                value_86 = value_85
                if not value_85:
                    value_87 = local_t2p_l2962_c6d30f3e06_83
                    value_86 = value_87
                value_88 = value_86
                if value_86:
                    value_89 = local_t2p_l2961_d12fe6e4bb_71
                    value_90 = local_t2p_l2960_92b5eae8dd_59
                    value_91 = value_89 != value_90
                    value_88 = value_91
                if value_88:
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
                value_92 = local_t2p_l2960_92b5eae8dd_59
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l2958_1aef39de95_1.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _storage._copy_722c8d56560652(value_93, False)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("get")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_95, value_96)
                        value_98 = value_97
                        if value_97:
                            value_99 = local_t2p_l2958_1aef39de95_1.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _storage._copy_722c8d56560652(value_99, False)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("get")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l2957_432cc1fd51_0.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _storage._copy_722c8d56560652(value_105, False)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("get")
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_104, value_110)
                            value_112 = not (value_111)
                            value_98 = value_112
                        if value_98:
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
                        value_113 = local_t2p_l2958_1aef39de95_1.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _storage._copy_722c8d56560652(value_113, False)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("set")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_115, value_116)
                        value_118 = value_117
                        if value_117:
                            value_119 = local_t2p_l2958_1aef39de95_1.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = _storage._copy_722c8d56560652(value_119, False)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell("set")
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l2957_432cc1fd51_0.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = _storage._copy_722c8d56560652(value_125, False)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell("set")
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_124, value_130)
                            value_132 = not (value_131)
                            value_118 = value_132
                        if value_118:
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
                        value_133 = local_t2p_l2957_432cc1fd51_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _storage._copy_722c8d56560652(value_133, False)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("writable")
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138)
                        value_140 = not (value_139)
                        if value_140:
                            _stmt_stack.append([])
                            try:
                                value_141 = local_t2p_l2958_1aef39de95_1.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = _storage._copy_722c8d56560652(value_141, False)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("writable")
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_143, value_144)
                                value_146 = value_145
                                if value_145:
                                    value_147 = local_t2p_l2958_1aef39de95_1.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _storage._copy_722c8d56560652(value_147, False)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("writable")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_149, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_152)
                                    value_146 = value_153
                                if value_146:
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
                                value_154 = local_t2p_l2958_1aef39de95_1.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = _storage._copy_722c8d56560652(value_154, False)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell("value")
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_156, value_157)
                                value_159 = value_158
                                if value_158:
                                    value_160 = local_t2p_l2958_1aef39de95_1.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _storage._copy_722c8d56560652(value_160, False)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell("value")
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l2957_432cc1fd51_0.get()
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _storage._copy_722c8d56560652(value_166, False)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell("value")
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_165, value_171)
                                    value_173 = not (value_172)
                                    value_159 = value_173
                                if value_159:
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
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb = False
def fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb(state, local_t2p_l2986_928f54bfa2_0, local_t2p_l2987_500d4e8520_1):
    "Generated function: fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb"
    global _linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb = True
    with state._heap.frame(state, (local_t2p_l2986_928f54bfa2_0, local_t2p_l2987_500d4e8520_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2987_500d4e8520_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2988_e06f566516_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2988_e06f566516_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2988_e06f566516_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.set called on non-object")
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
                value_13 = local_t2p_l2987_500d4e8520_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2989_ac45644fe9_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2989_ac45644fe9_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2988_e06f566516_6
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2989_ac45644fe9_18
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2987_500d4e8520_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2987_500d4e8520_1.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 < 4.0
                if value_36:
                    value_38 = local_t2p_l2988_e06f566516_6
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_37 = value_39
                else:
                    value_40 = local_t2p_l2987_500d4e8520_1.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(3.0)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_37 = value_43
                value_44 = _Cell(value_37)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e(state, value_22, value_25, value_30, value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                _stmt_stack[-1].append(value_47)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de = False
def fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de(state, local_t2p_l2997_9edd02748a_0, local_t2p_l2998_84fcc5a97f_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de"
    global _linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de = True
    with state._heap.frame(state, (local_t2p_l2997_9edd02748a_0, local_t2p_l2998_84fcc5a97f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2998_84fcc5a97f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect.getOwnPropertyDescriptor called on non-object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2997_9edd02748a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2998_84fcc5a97f_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_13, value_15)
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

_linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4 = False
def fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4(state, local_t2p_l3059_e17b1495a5_0):
    "Generated function: fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4"
    global _linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4 = True
    with state._heap.frame(state, (local_t2p_l3059_e17b1495a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l3060_d7dffe13b2_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l3060_d7dffe13b2_2)
                    value_5 = value_4
                local_t2p_l3061_cc8022d6d4_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3061_cc8022d6d4_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3062_fcd4418959_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l3062_fcd4418959_6
                            value_9 = local_t2p_l3059_e17b1495a5_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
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
                                value_16 = local_t2p_l3061_cc8022d6d4_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l3059_e17b1495a5_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l3062_fcd4418959_6
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_19.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_19.cells[value_22].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(value_24))
                                    value_26 = len(value_17.cells)
                                    value_17.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_17.capacity != value_25:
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
                                value_27 = local_t2p_l3062_fcd4418959_6
                                value_28 = value_27 + 1.0
                                local_t2p_l3062_fcd4418959_6 = value_28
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
                value_29 = local_t2p_l3061_cc8022d6d4_5
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30)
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

_linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3 = False
def fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3(state, local_t2p_l3159_1899719eaf_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3"
    global _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3 = True
    with state._heap.frame(state, (local_t2p_l3159_1899719eaf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3159_1899719eaf_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("preventExtensions")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3160_2ef7bd4e38_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3160_2ef7bd4e38_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l3160_2ef7bd4e38_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                local_t2p_l3161_8ef69239fd_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3161_8ef69239fd_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l3160_2ef7bd4e38_6
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                local_t2p_l3162_cce26b36bb_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3162_cce26b36bb_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3162_cce26b36bb_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("preventExtensions")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3163_557b80c921_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3163_557b80c921_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3163_557b80c921_22
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3161_8ef69239fd_11
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_29)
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
                value_31 = local_t2p_l3163_557b80c921_22
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3162_cce26b36bb_16
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l3161_8ef69239fd_11
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        value_39 = _Cell(value_38)
                        value_40 = _Vector([value_39], 1)
                        local_t2p_l3164_ac9d3cfd14_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l3164_ac9d3cfd14_40)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_36, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46)
                value_48 = not (value_47)
                if value_48:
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
                value_49 = local_t2p_l3161_8ef69239fd_11
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("'preventExtensions' on proxy: trap returned truish but the proxy target is extensible")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53)
                        _stmt_stack[-1].append(value_54)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4 = False
def fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4 = True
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
                value_3 = _Cell("pop")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261 = False
def fn_t2p_rt_core_ts_t2p_top_273070____bd61417261(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273070____bd61417261"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_273070____bd61417261 = True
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
                value_3 = _Cell("forEach")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74 = False
def fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74 = True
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
                value_3 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayLastIndexOf_207397___8373cbdaf5), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202 = False
def fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273523____3db4fd1202 = True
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
                value_3 = _Cell("indexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337 = False
def fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337 = True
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
                value_3 = _Cell("slice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e = False
def fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e = True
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
                value_3 = _Cell("trimStart")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d = False
def fn_t2p_rt_core_ts_t2p_top_275167____c00513037d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275167____c00513037d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_275167____c00513037d = True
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
                value_3 = _Cell("split")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636 = False
def fn_t2p_rt_core_ts_t2p_top_275214____048357f636(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275214____048357f636"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275214____048357f636 = True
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
                value_3 = _Cell("replace")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3), (state, ))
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

_linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b = False
def fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b(state, local_t2p_l3228_178f1589fd_0, local_t2p_l3229_37f4c55120_1):
    "Generated function: fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b"
    global _linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b = True
    with state._heap.frame(state, (local_t2p_l3228_178f1589fd_0, local_t2p_l3229_37f4c55120_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3228_178f1589fd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("array-entries")
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_7, value_8, value_10)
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

_linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb = False
def fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, local_t2p_l3280_fcac4ce013_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb"
    global _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb, unit_51fda80c043a, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb = True
    with state._heap.frame(state, (local_t2p_l3280_fcac4ce013_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3280_fcac4ce013_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3280_fcac4ce013_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l3280_fcac4ce013_0.get()
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                local_t2p_l3281_6ef702e8f3_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3281_6ef702e8f3_12
                value_15 = _roots.keep(len(value_14.encode('utf-16-le')) // 2)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_17 <= 128.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l3280_fcac4ce013_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 6:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_21)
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
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l3281_6ef702e8f3_12
                        value_24 = value_23.encode('utf-16-le')
                        def value_25(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_26 = value_25(value_24)
                        local_t2p_l3282_35d285cc9b_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l3282_35d285cc9b_26)
                    value_29 = value_28
                local_t2p_l3283_e4e2975c1a_29 = value_29
                _roots.scopes[-1].append(local_t2p_l3283_e4e2975c1a_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l3283_e4e2975c1a_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = 55.0
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_35 = value_32.cells[value_34].get()
                local_t2p_l3284_e369f983cb_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = local_t2p_l3283_e4e2975c1a_29
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = local_t2p_l3283_e4e2975c1a_29
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = float(value_42)
                value_44 = value_43 - 56.0
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_47 = value_38.cells[value_46].get()
                local_t2p_l3285_c56f8236ee_47 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l3284_e369f983cb_35
                value_50 = value_49 >= 55296.0
                value_51 = value_50
                if value_50:
                    value_52 = local_t2p_l3284_e369f983cb_35
                    value_53 = value_52 <= 56319.0
                    value_51 = value_53
                value_54 = value_51
                if not value_51:
                    value_55 = local_t2p_l3285_c56f8236ee_47
                    value_56 = value_55 >= 56320.0
                    value_57 = value_56
                    if value_56:
                        value_58 = local_t2p_l3285_c56f8236ee_47
                        value_59 = value_58 <= 57343.0
                        value_57 = value_59
                    value_54 = value_57
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l3280_fcac4ce013_0.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60.tag != 6:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_62)
                        return value_63
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l3283_e4e2975c1a_29
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = 0.0
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = 56.0
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_67 < 0 or value_69 < value_67 or value_69 > len(value_65.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_70 = _roots.keep(bytearray())
                for value_71 in range(value_67, value_69):
                    value_72 = _roots.keep(value_65.cells[value_71].get())
                    if not (0 <= value_72 <= 65535) or int(value_72) != value_72:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_73 = int(value_72)
                    value_70.append(value_73 & 255)
                    value_70.append(value_73 >> 8)
                try:
                    value_74 = value_70.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_75 = "Symbol(" + value_74
                value_76 = value_75 + "...<omitted>..."
                value_77 = local_t2p_l3283_e4e2975c1a_29
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l3283_e4e2975c1a_29
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = len(value_80.cells)
                value_82 = int(value_81) & ((1 << 64) - 1)
                value_83 = float(value_82)
                value_84 = value_83 - 56.0
                value_85 = value_84
                if math.isnan(value_85):
                    value_85 = 0
                elif math.isinf(value_85):
                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                else:
                    value_85 = int(value_85)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = local_t2p_l3283_e4e2975c1a_29
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = len(value_88.cells)
                value_90 = int(value_89) & ((1 << 64) - 1)
                value_91 = float(value_90)
                value_92 = value_91
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                if value_86 < 0 or value_93 < value_86 or value_93 > len(value_78.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_94 = _roots.keep(bytearray())
                for value_95 in range(value_86, value_93):
                    value_96 = _roots.keep(value_78.cells[value_95].get())
                    if not (0 <= value_96 <= 65535) or int(value_96) != value_96:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_97 = int(value_96)
                    value_94.append(value_97 & 255)
                    value_94.append(value_97 >> 8)
                try:
                    value_98 = value_94.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_99 = value_76 + value_98
                value_100 = value_99 + ")"
                return value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d = False
def fn_t2p_rt_core_ts_setData_288620____17f18fa49d(state, local_t2p_l3300_7db9375bac_0):
    "Generated function: fn_t2p_rt_core_ts_setData_288620____17f18fa49d"
    global _linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setData_288620____17f18fa49d = True
    with state._heap.frame(state, (local_t2p_l3300_7db9375bac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3300_7db9375bac_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l3300_7db9375bac_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l3301_3ebd075ef5_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l3301_3ebd075ef5_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3301_3ebd075ef5_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 18
                            if value_13:
                                try:
                                    value_14 = local_t2p_l3301_3ebd075ef5_9
                                    if value_14.tag != 18:
                                        raise PortableFault(1, None)
                                    value_15 = value_14._read(0)
                                    _roots.operands[0].append(value_15)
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
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l3301_3ebd075ef5_9
                            value_17 = _storage._read_tag_bd2038ed2e069f(value_16, _roots.operands[-1])
                            value_18 = value_17 == 17
                            if value_18:
                                try:
                                    value_19 = local_t2p_l3301_3ebd075ef5_9
                                    if value_19.tag != 17:
                                        raise PortableFault(1, None)
                                    value_20 = value_19._read(0)
                                    _roots.operands[0].append(value_20)
                                    return value_20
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
                value_21 = _Cell("not a Map or Set")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21)
                _stmt_stack[-1].append(value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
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

_linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b = False
def fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, local_t2p_l3319_f8c299f28e_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b"
    global _linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b = True
    with state._heap.frame(state, (local_t2p_l3319_f8c299f28e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3319_f8c299f28e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3319_f8c299f28e_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5.tag != 6:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_7)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3319_f8c299f28e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 != 7
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l3319_f8c299f28e_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14)
                        return value_15
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l3319_f8c299f28e_0.get()
                if value_16.tag != 7:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                value_20 = _storage._copy_bd2038ed2e069f(value_19, False)
                local_t2p_l3320_0f29162ea1_20 = value_20
                _roots.scopes[-1].append(local_t2p_l3320_0f29162ea1_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3320_0f29162ea1_20
                value_23 = _storage._read_tag_bd2038ed2e069f(value_22, _roots.operands[-1])
                value_24 = value_23 == 3
                if value_24:
                    try:
                        return "[object Array]"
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
                value_25 = local_t2p_l3320_0f29162ea1_20
                value_26 = _storage._read_tag_bd2038ed2e069f(value_25, _roots.operands[-1])
                value_27 = value_26 == 19
                if value_27:
                    try:
                        return "#<WeakMap>"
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
                value_28 = local_t2p_l3320_0f29162ea1_20
                value_29 = _storage._read_tag_bd2038ed2e069f(value_28, _roots.operands[-1])
                value_30 = value_29 == 20
                if value_30:
                    try:
                        return "#<WeakSet>"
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
                value_31 = local_t2p_l3320_0f29162ea1_20
                value_32 = _storage._read_tag_bd2038ed2e069f(value_31, _roots.operands[-1])
                value_33 = value_32 == 17
                if value_33:
                    try:
                        return "#<Map>"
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
                value_34 = local_t2p_l3320_0f29162ea1_20
                value_35 = _storage._read_tag_bd2038ed2e069f(value_34, _roots.operands[-1])
                value_36 = value_35 == 18
                if value_36:
                    try:
                        return "#<Set>"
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
                value_37 = local_t2p_l3320_0f29162ea1_20
                value_38 = _storage._read_tag_bd2038ed2e069f(value_37, _roots.operands[-1])
                value_39 = value_38 == 5
                value_40 = value_39
                if value_39:
                    value_41 = local_t2p_l3320_0f29162ea1_20
                    if value_41.tag != 5:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(3)
                    value_43 = _roots.keep(len(value_42.encode('utf-16-le')) // 2)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = float(value_44)
                    value_46 = value_45 <= 100.0
                    value_40 = value_46
                if value_40:
                    try:
                        value_47 = local_t2p_l3320_0f29162ea1_20
                        if value_47.tag != 5:
                            raise PortableFault(1, None)
                        value_48 = value_47._read(3)
                        return value_48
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
                value_49 = local_t2p_l3320_0f29162ea1_20
                value_50 = _storage._read_tag_bd2038ed2e069f(value_49, _roots.operands[-1])
                value_51 = value_50 == 9
                if value_51:
                    try:
                        value_52 = local_t2p_l3320_0f29162ea1_20
                        if value_52.tag != 9:
                            raise PortableFault(1, None)
                        value_53 = value_52._read(0)
                        value_54 = value_53 + "() { [native code] }"
                        value_55 = "function " + value_54
                        return value_55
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
                value_56 = local_t2p_l3320_0f29162ea1_20
                value_57 = _storage._read_tag_bd2038ed2e069f(value_56, _roots.operands[-1])
                value_58 = value_57 == 10
                if value_58:
                    try:
                        value_59 = local_t2p_l3320_0f29162ea1_20
                        if value_59.tag != 10:
                            raise PortableFault(1, None)
                        value_60 = value_59._read(0)
                        value_61 = value_60 + "() { [native code] }"
                        value_62 = "function " + value_61
                        return value_62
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
                value_63 = local_t2p_l3320_0f29162ea1_20
                value_64 = _storage._read_tag_bd2038ed2e069f(value_63, _roots.operands[-1])
                value_65 = value_64 == 0
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l3319_f8c299f28e_0.get()
                        _stmt_stack[-1].append(value_66)
                        if value_66.tag != 7:
                            raise PortableFault(1, None)
                        value_67 = value_66._read(0)
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[8].get() if value_68._addressed & (1 << 8) else value_68._fields[8])
                        value_70 = value_69 == "WeakMap"
                        value_71 = value_70
                        if not value_70:
                            value_72 = local_t2p_l3319_f8c299f28e_0.get()
                            _stmt_stack[-1].append(value_72)
                            if value_72.tag != 7:
                                raise PortableFault(1, None)
                            value_73 = value_72._read(0)
                            _stmt_stack[-1].append(value_73)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = (value_74._fields[8].get() if value_74._addressed & (1 << 8) else value_74._fields[8])
                            value_76 = value_75 == "WeakSet"
                            value_71 = value_76
                        if value_71:
                            try:
                                value_77 = local_t2p_l3319_f8c299f28e_0.get()
                                if value_77.tag != 7:
                                    raise PortableFault(1, None)
                                value_78 = value_77._read(0)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_80 = (value_79._fields[8].get() if value_79._addressed & (1 << 8) else value_79._fields[8])
                                value_81 = "#<" + value_80
                                value_82 = value_81 + ">"
                                return value_82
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
                        value_83 = local_t2p_l3319_f8c299f28e_0.get()
                        _stmt_stack[-1].append(value_83)
                        if value_83.tag != 7:
                            raise PortableFault(1, None)
                        value_84 = value_83._read(0)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("toString")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_85, value_86)
                        value_88 = value_87 >= 0.0
                        value_89 = value_88
                        if not value_88:
                            value_90 = local_t2p_l3319_f8c299f28e_0.get()
                            _stmt_stack[-1].append(value_90)
                            if value_90.tag != 7:
                                raise PortableFault(1, None)
                            value_91 = value_90._read(0)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = value_93.tag
                            value_95 = value_94 == 1
                            value_89 = value_95
                        if value_89:
                            try:
                                return "[object Object]"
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
                        value_96 = local_t2p_l3319_f8c299f28e_0.get()
                        _stmt_stack[-1].append(value_96)
                        if value_96.tag != 7:
                            raise PortableFault(1, None)
                        value_97 = value_96._read(0)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_100, value_104)
                        if value_105:
                            try:
                                return "#<Object>"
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
                value_106 = _Cell("t2p: weak collection diagnostics need side-effect-free inspection for this object kind")
                _stmt_stack[-1].append(value_106)
                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_106)
                _stmt_stack[-1].append(value_107)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30 = False
def fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30(state, local_t2p_l3333_71fb1aca8e_0, local_t2p_l3334_6023e9d619_1):
    "Generated function: fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30"
    global _linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30 = True
    with state._heap.frame(state, (local_t2p_l3333_71fb1aca8e_0, local_t2p_l3334_6023e9d619_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3333_71fb1aca8e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l3333_71fb1aca8e_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("WeakRef")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("deref")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l3333_71fb1aca8e_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, value_12, value_13, value_16)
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
                value_18 = state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3333_71fb1aca8e_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19.tag != 7:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                state._heap.poll()
                if not isinstance(value_18, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                value_22 = _roots.keep(value_18.entries.get(id(value_20)))
                if value_22 is None:
                    value_23 = value_21
                else:
                    value_24 = _storage._copy_722c8d56560652(value_22[1], False)
                    _stmt_stack[-1].append(value_24)
                    value_23 = value_24
                value_25 = _roots.keep(value_23)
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

_linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3 = False
def fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3(state, local_t2p_l3369_acfb73e2cc_0, local_t2p_l3370_96cb4c03b2_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3"
    global _linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3, unit_4d89f1d7a209, unit_8bbb157562b1, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3 = True
    with state._heap.frame(state, (local_t2p_l3369_acfb73e2cc_0, local_t2p_l3370_96cb4c03b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3369_acfb73e2cc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l3369_acfb73e2cc_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                            value_10 = _storage._copy_bd2038ed2e069f(value_9, False)
                            local_t2p_l3371_166bbca1dc_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l3371_166bbca1dc_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l3371_166bbca1dc_10
                            value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                            value_14 = value_13 == 26
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l3371_166bbca1dc_10
                                if value_16.tag != 26:
                                    raise PortableFault(1, None)
                                value_17 = value_16._read(0)
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_21)
                                value_23 = not (value_22)
                                value_15 = value_23
                            if value_15:
                                with _roots.heap.scope_context:
                                    try:
                                        value_24 = local_t2p_l3371_166bbca1dc_10
                                        if value_24.tag != 26:
                                            raise PortableFault(1, None)
                                        value_25 = value_24._read(0)
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                                        local_t2p_l3372_531656af22_28 = value_28
                                        _roots.scopes[-1].append(local_t2p_l3372_531656af22_28)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_30 = None
                                        try:
                                            value_32 = local_t2p_l3371_166bbca1dc_10
                                            if value_32.tag != 26:
                                                raise PortableFault(1, None)
                                            value_33 = value_32._read(0)
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            value_31 = value_34
                                        except PortableFault as value_35:
                                            value_30 = value_35
                                            value_31 = None
                                        if value_30 is not None:
                                            raise value_30
                                        value_31._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l3372_531656af22_28
                                        value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                                        value_38 = value_37 == 3
                                        value_39 = value_38
                                        if not value_38:
                                            value_40 = local_t2p_l3372_531656af22_28
                                            value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                                            value_42 = value_41 == 2
                                            value_39 = value_42
                                        value_43 = value_39
                                        if not value_39:
                                            value_44 = local_t2p_l3372_531656af22_28
                                            value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                                            value_46 = value_45 == 4
                                            value_43 = value_46
                                        if value_43:
                                            value_48 = local_t2p_l3372_531656af22_28
                                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_50)
                                            value_52 = value_51 + " "
                                            value_53 = local_t2p_l3372_531656af22_28
                                            value_54 = _storage._copy_722c8d56560652(value_53, False)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_55)
                                            value_57 = value_52 + value_56
                                            value_47 = value_57
                                        else:
                                            value_58 = local_t2p_l3372_531656af22_28
                                            value_59 = _storage._copy_722c8d56560652(value_58, False)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_60)
                                            value_47 = value_61
                                        local_t2p_l3373_b24b03fb94_61 = value_47
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = local_t2p_l3373_b24b03fb94_61
                                        value_64 = value_63 + " is not a function"
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_65)
                                        _stmt_stack[-1].append(value_66)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_67 = -(1.0)
                                        return value_67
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
                value_68 = local_t2p_l3369_acfb73e2cc_0.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3370_96cb4c03b2_1.get()
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_70, value_72)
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

_linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f = False
def fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, local_t2p_l3384_6e52bfec22_0, local_t2p_l3385_0b80a254b6_1, local_t2p_l3386_3f66ed46ab_2):
    "Generated function: fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f"
    global _linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f = True
    with state._heap.frame(state, (local_t2p_l3384_6e52bfec22_0, local_t2p_l3385_0b80a254b6_1, local_t2p_l3386_3f66ed46ab_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3385_0b80a254b6_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3387_ae16cd964f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3387_ae16cd964f_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3387_ae16cd964f_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l3387_ae16cd964f_7
                    value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                    value_15 = value_14 == 1
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3384_6e52bfec22_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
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
                value_18 = local_t2p_l3386_3f66ed46ab_2.get()
                if value_18:
                    value_19 = "add"
                else:
                    value_19 = "set"
                local_t2p_l3388_65cb7297a8_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3384_6e52bfec22_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3388_65cb7297a8_19
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l3389_fb5bc52b41_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l3389_fb5bc52b41_26.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_30)
                value_32 = not (value_31)
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l3389_fb5bc52b41_26.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2(state, value_35)
                        value_37 = value_36 + "' returned for property '"
                        value_38 = "'" + value_37
                        value_39 = local_t2p_l3388_65cb7297a8_19
                        value_40 = value_39 + "' of object '"
                        value_41 = local_t2p_l3384_6e52bfec22_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_43)
                        value_45 = value_44 + "' is not a function"
                        value_46 = value_40 + value_45
                        value_47 = value_38 + value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_48)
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
                value_50 = local_t2p_l3387_ae16cd964f_7
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4(state, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l3390_22cc3b2b6c_53 = _roots.bind(_Cell(value_53))
            except (_Return, _Thrown) as _stmt_error:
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
                            value_57 = local_t2p_l3390_22cc3b2b6c_53.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _storage._copy_722c8d56560652(value_57, False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(0.0)
                            _stmt_stack[-1].append(value_60)
                            value_61 = fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3(state, value_59, value_60)
                            local_t2p_l3391_4244a32e07_61 = value_61
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_63 = local_t2p_l3391_4244a32e07_61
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
                                            value_66 = local_t2p_l3390_22cc3b2b6c_53.get()
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _storage._copy_722c8d56560652(value_66, False)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = local_t2p_l3391_4244a32e07_61
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_68, value_70)
                                            _stmt_stack[-1].append(value_71)
                                            local_t2p_l3392_6f6c32a0a2_71 = _roots.bind(_Cell(value_71))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_73 = local_t2p_l3386_3f66ed46ab_2.get()
                                            if value_73:
                                                def value_74():
                                                    nonlocal local_t2p_l3388_65cb7297a8_19, local_t2p_l3391_4244a32e07_61
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l3389_fb5bc52b41_26.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l3384_6e52bfec22_0.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_81 = local_t2p_l3392_6f6c32a0a2_71.get()
                                                                value_82 = _storage._copy_722c8d56560652(value_81, False)
                                                                value_83 = _Cell(value_82)
                                                                value_84 = _Vector([value_83], 1)
                                                                local_t2p_l3393_5dce145151_84 = _roots.bind(_Cell(value_84))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_86 = _roots.keep(local_t2p_l3393_5dce145151_84)
                                                            value_87 = value_86
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_77, value_80, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                value_74()
                                            else:
                                                def value_90():
                                                    nonlocal local_t2p_l3388_65cb7297a8_19, local_t2p_l3391_4244a32e07_61
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_91 = local_t2p_l3392_6f6c32a0a2_71.get()
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _storage._read_tag_722c8d56560652(value_91, _roots.operands[-1])
                                                            value_93 = value_92 != 7
                                                            if value_93:
                                                                with _roots.heap.statement_context:
                                                                    value_94 = local_t2p_l3392_6f6c32a0a2_71.get()
                                                                    _stmt_stack[-1].append(value_94)
                                                                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = _Cell(value_95)
                                                                    _stmt_stack[-1].append(value_96)
                                                                    value_97 = fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_96)
                                                                    value_98 = value_97 + " is not an entry object"
                                                                    value_99 = "Iterator value " + value_98
                                                                    value_100 = _Cell(value_99)
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    raise _Return(value_101)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l3392_6f6c32a0a2_71.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = _storage._copy_722c8d56560652(value_102, False)
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = _Cell("0")
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            local_t2p_l3394_baffc59724_106 = value_106
                                                            _roots.scopes[-1].append(local_t2p_l3394_baffc59724_106)
                                                        with _roots.heap.statement_context:
                                                            value_108 = local_t2p_l3392_6f6c32a0a2_71.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = _storage._copy_722c8d56560652(value_108, False)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = _Cell(value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = _Cell("1")
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, value_111)
                                                            _stmt_stack[-1].append(value_112)
                                                            local_t2p_l3395_8038c18e66_112 = value_112
                                                            _roots.scopes[-1].append(local_t2p_l3395_8038c18e66_112)
                                                        with _roots.heap.statement_context:
                                                            value_114 = local_t2p_l3389_fb5bc52b41_26.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = local_t2p_l3384_6e52bfec22_0.get()
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _storage._copy_722c8d56560652(value_117, False)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_120 = local_t2p_l3394_baffc59724_106
                                                                    value_121 = _storage._copy_722c8d56560652(value_120, False)
                                                                    value_122 = _Cell(value_121)
                                                                    value_123 = local_t2p_l3395_8038c18e66_112
                                                                    value_124 = _storage._copy_722c8d56560652(value_123, False)
                                                                    value_125 = _Cell(value_124)
                                                                    value_126 = _Vector([value_122, value_125], 2)
                                                                    local_t2p_l3396_14d7c2dad8_126 = _roots.bind(_Cell(value_126))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_128 = _roots.keep(local_t2p_l3396_14d7c2dad8_126)
                                                                value_129 = value_128
                                                            value_130 = _Cell(value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_116, value_119, value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                value_90()
                                        _stmt_stack.append([])
                                        try:
                                            value_132 = local_t2p_l3390_22cc3b2b6c_53.get()
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _storage._copy_722c8d56560652(value_132, False)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell(value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = local_t2p_l3391_4244a32e07_61
                                            value_136 = value_135 + 1.0
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = fn_t2p_rt_core_ts_collectionNext_298068____86bf5ffff3(state, value_134, value_137)
                                            local_t2p_l3391_4244a32e07_61 = value_138
                                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_56.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l3397_1473bcac19_138 = _roots.bind(_Cell(value_56.value))
                                _stmt_stack.append([])
                                try:
                                    value_140 = None
                                    try:
                                        try:
                                            def value_142():
                                                nonlocal local_t2p_l3388_65cb7297a8_19
                                                _stmt_stack.append([])
                                                try:
                                                    value_143 = local_t2p_l3390_22cc3b2b6c_53.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _storage._copy_722c8d56560652(value_143, False)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _Cell(value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_145)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                            if value_141.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l3398_792d8bd1de_146 = _roots.bind(_Cell(value_141.value))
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
                                    value_148 = local_t2p_l3397_1473bcac19_138.get()
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _storage._copy_722c8d56560652(value_148, False)
                                    _stmt_stack[-1].append(value_149)
                                    raise _Thrown("_exception_722c8d56560652", value_149, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l3384_6e52bfec22_0.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _storage._copy_722c8d56560652(value_150, False)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727 = False
def fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727(state, local_t2p_l3462_c8c926eca0_0, local_t2p_l3463_1e9ec76b6c_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_68a6b4a727 = True
    with state._heap.frame(state, (local_t2p_l3462_c8c926eca0_0, local_t2p_l3463_1e9ec76b6c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3462_c8c926eca0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l3462_c8c926eca0_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._copy_722c8d56560652(value_7, False)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_73e301235121.fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l3463_1e9ec76b6c_1.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._copy_722c8d56560652(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_11, value_14)
                    value_16 = value_15 >= 0.0
                    value_6 = value_16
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

_linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575 = False
def fn_t2p_rt_core_ts_mapGet_309866____156d056575(state, local_t2p_l3476_289290005a_0, local_t2p_l3477_56ed6d0db1_1):
    "Generated function: fn_t2p_rt_core_ts_mapGet_309866____156d056575"
    global _linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapGet_309866____156d056575 = True
    with state._heap.frame(state, (local_t2p_l3476_289290005a_0, local_t2p_l3477_56ed6d0db1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3476_289290005a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("get")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3478_580a49d891_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3478_580a49d891_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3478_580a49d891_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3477_56ed6d0db1_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_10, value_15)
                local_t2p_l3479_a63f242e84_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3479_a63f242e84_16
                value_19 = value_18 >= 0.0
                if value_19:
                    value_21 = local_t2p_l3478_580a49d891_7
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l3479_a63f242e84_16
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
                    _stmt_stack[-1].append(value_28)
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_20 = value_29
                else:
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_30)
                    value_20 = value_30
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

def fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, local_t2p_l3561_a47e64c0b1_0, local_t2p_l3562_9e34bd2753_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319"
    with state._heap.frame(state, (local_t2p_l3561_a47e64c0b1_0, local_t2p_l3562_9e34bd2753_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3563_01dfb641a8_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3563_01dfb641a8_2
                            value_5 = local_t2p_l3561_a47e64c0b1_0.get()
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
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l3561_a47e64c0b1_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l3563_01dfb641a8_2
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
                                value_18 = local_t2p_l3562_9e34bd2753_1.get()
                                value_19 = value_17 == value_18
                                if value_19:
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
                                value_20 = local_t2p_l3563_01dfb641a8_2
                                value_21 = value_20 + 1.0
                                local_t2p_l3563_01dfb641a8_2 = value_21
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

_linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917 = False
def fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, local_t2p_l3623_c5f71b5a63_0, local_t2p_l3624_dab8221765_1, local_t2p_l3625_c6a254cbc3_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917"
    global _linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917 = True
    with state._heap.frame(state, (local_t2p_l3623_c5f71b5a63_0, local_t2p_l3624_dab8221765_1, local_t2p_l3625_c6a254cbc3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3623_c5f71b5a63_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3624_dab8221765_1.get()
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3625_c6a254cbc3_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_6, value_10, value_12)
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

_linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c = False
def fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c(state, local_t2p_l3915_bdf819814d_0, local_t2p_l3916_7db7851cf3_1, local_t2p_l3917_4b74573181_2, local_t2p_l3918_19034430cf_3, local_t2p_l3919_3be00460d1_4) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c"
    global _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c = True
    with state._heap.frame(state, (local_t2p_l3915_bdf819814d_0, local_t2p_l3916_7db7851cf3_1, local_t2p_l3917_4b74573181_2, local_t2p_l3918_19034430cf_3, local_t2p_l3919_3be00460d1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3915_bdf819814d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3916_7db7851cf3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3920_6a8fe6e781_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3920_6a8fe6e781_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3920_6a8fe6e781_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 8
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: ++/-- of a BigInt property through this update form is not translated yet")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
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
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3920_6a8fe6e781_14
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_23)
                local_t2p_l3921_6d73e42237_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l3921_6d73e42237_24
                value_27 = local_t2p_l3917_4b74573181_2.get()
                value_28 = value_26 + value_27
                local_t2p_l3922_792b88b390_28 = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l3915_bdf819814d_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3916_7db7851cf3_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3922_792b88b390_28
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3919_3be00460d1_4.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_32, value_35, value_39, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l3918_19034430cf_3.get()
                if value_43:
                    value_45 = local_t2p_l3921_6d73e42237_24
                    value_44 = value_45
                else:
                    value_46 = local_t2p_l3922_792b88b390_28
                    value_44 = value_46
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

_linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00 = False
def fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, local_t2p_l3999_ec311db76f_0, local_t2p_l4000_3044614cec_1):
    "Generated function: fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00"
    global _linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00 = True
    with state._heap.frame(state, (local_t2p_l3999_ec311db76f_0, local_t2p_l4000_3044614cec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3999_ec311db76f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4000_3044614cec_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_11)
                    value_13 = not (value_12)
                    value_8 = value_13
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Rem")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3999_ec311db76f_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l4000_3044614cec_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, value_14, value_17, value_20)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3999_ec311db76f_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_24)
                value_26 = local_t2p_l4000_3044614cec_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_28)
                if value_29 == 0.0:
                    value_30 = float('nan')
                else:
                    try:
                        value_30 = math.fmod(value_25, value_29)
                    except ValueError:
                        value_30 = float('nan')
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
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

_linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5 = False
def fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5(state, local_t2p_l4017_fed8cff19c_0, local_t2p_l4018_88131d7806_1, local_t2p_l4019_610aa29589_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5"
    global _linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5 = True
    with state._heap.frame(state, (local_t2p_l4017_fed8cff19c_0, local_t2p_l4018_88131d7806_1, local_t2p_l4019_610aa29589_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l4018_88131d7806_1.get()
                local_t2p_l4020_efd975959a_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4020_efd975959a_4
                value_7 = local_t2p_l4019_610aa29589_2.get()
                value_8 = value_6 < value_7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l4017_fed8cff19c_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l4020_efd975959a_4
                    value_13 = value_12
                    if math.isnan(value_13):
                        value_13 = 0
                    elif math.isinf(value_13):
                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                    else:
                        value_13 = int(value_13)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    if value_14 < 0 or value_14 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_15 = value_11.cells[value_14].get()
                    value_16 = value_15 == 43.0
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l4017_fed8cff19c_0.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4020_efd975959a_4
                        value_21 = value_20
                        if math.isnan(value_21):
                            value_21 = 0
                        elif math.isinf(value_21):
                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                        else:
                            value_21 = int(value_21)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        if value_22 < 0 or value_22 >= len(value_19.cells):
                            raise PortableFault(1, None)
                        value_23 = value_19.cells[value_22].get()
                        value_24 = value_23 == 45.0
                        value_17 = value_24
                    value_9 = value_17
                if value_9:
                    try:
                        value_25 = local_t2p_l4020_efd975959a_4
                        value_26 = value_25 + 1.0
                        local_t2p_l4020_efd975959a_4 = value_26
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
                value_27 = local_t2p_l4020_efd975959a_4
                local_t2p_l4021_19f52cd4ee_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l4020_efd975959a_4
                        value_30 = local_t2p_l4019_610aa29589_2.get()
                        value_31 = value_29 < value_30
                        value_32 = value_31
                        if value_31:
                            value_33 = local_t2p_l4017_fed8cff19c_0.get()
                            _stmt_stack[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l4020_efd975959a_4
                            value_36 = value_35
                            if math.isnan(value_36):
                                value_36 = 0
                            elif math.isinf(value_36):
                                value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                            else:
                                value_36 = int(value_36)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            if value_37 < 0 or value_37 >= len(value_34.cells):
                                raise PortableFault(1, None)
                            value_38 = value_34.cells[value_37].get()
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_39)
                            value_32 = value_40
                        value_41 = value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_41:
                        break
                    try:
                        try:
                            value_42 = local_t2p_l4020_efd975959a_4
                            value_43 = value_42 + 1.0
                            local_t2p_l4020_efd975959a_4 = value_43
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
            try:
                value_44 = local_t2p_l4020_efd975959a_4
                value_45 = local_t2p_l4021_19f52cd4ee_27
                value_46 = value_44 > value_45
                local_t2p_l4022_dc8992304b_46 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4023_23c687c7b5_47 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l4020_efd975959a_4
                value_50 = local_t2p_l4019_610aa29589_2.get()
                value_51 = value_49 < value_50
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l4017_fed8cff19c_0.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l4020_efd975959a_4
                    value_56 = value_55
                    if math.isnan(value_56):
                        value_56 = 0
                    elif math.isinf(value_56):
                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                    else:
                        value_56 = int(value_56)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    if value_57 < 0 or value_57 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_58 = value_54.cells[value_57].get()
                    value_59 = value_58 == 46.0
                    value_52 = value_59
                if value_52:
                    try:
                        value_60 = local_t2p_l4020_efd975959a_4
                        value_61 = value_60 + 1.0
                        local_t2p_l4020_efd975959a_4 = value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_62 = local_t2p_l4020_efd975959a_4
                        local_t2p_l4024_f129c921a3_62 = value_62
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l4020_efd975959a_4
                                value_65 = local_t2p_l4019_610aa29589_2.get()
                                value_66 = value_64 < value_65
                                value_67 = value_66
                                if value_66:
                                    value_68 = local_t2p_l4017_fed8cff19c_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l4020_efd975959a_4
                                    value_71 = value_70
                                    if math.isnan(value_71):
                                        value_71 = 0
                                    elif math.isinf(value_71):
                                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                    else:
                                        value_71 = int(value_71)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    if value_72 < 0 or value_72 >= len(value_69.cells):
                                        raise PortableFault(1, None)
                                    value_73 = value_69.cells[value_72].get()
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_74)
                                    value_67 = value_75
                                value_76 = value_67
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_76:
                                break
                            try:
                                try:
                                    value_77 = local_t2p_l4020_efd975959a_4
                                    value_78 = value_77 + 1.0
                                    local_t2p_l4020_efd975959a_4 = value_78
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
                    try:
                        value_79 = local_t2p_l4020_efd975959a_4
                        value_80 = local_t2p_l4024_f129c921a3_62
                        value_81 = value_79 > value_80
                        local_t2p_l4023_23c687c7b5_47 = value_81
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
                value_82 = local_t2p_l4022_dc8992304b_46
                value_83 = not (value_82)
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l4023_23c687c7b5_47
                    value_86 = not (value_85)
                    value_84 = value_86
                if value_84:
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
                value_87 = local_t2p_l4020_efd975959a_4
                value_88 = local_t2p_l4019_610aa29589_2.get()
                value_89 = value_87 < value_88
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l4017_fed8cff19c_0.get()
                    _stmt_stack[-1].append(value_91)
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l4020_efd975959a_4
                    value_94 = value_93
                    if math.isnan(value_94):
                        value_94 = 0
                    elif math.isinf(value_94):
                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                    else:
                        value_94 = int(value_94)
                    value_95 = int(value_94) & ((1 << 64) - 1)
                    if value_95 < 0 or value_95 >= len(value_92.cells):
                        raise PortableFault(1, None)
                    value_96 = value_92.cells[value_95].get()
                    value_97 = value_96 == 101.0
                    value_98 = value_97
                    if not value_97:
                        value_99 = local_t2p_l4017_fed8cff19c_0.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l4020_efd975959a_4
                        value_102 = value_101
                        if math.isnan(value_102):
                            value_102 = 0
                        elif math.isinf(value_102):
                            value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                        else:
                            value_102 = int(value_102)
                        value_103 = int(value_102) & ((1 << 64) - 1)
                        if value_103 < 0 or value_103 >= len(value_100.cells):
                            raise PortableFault(1, None)
                        value_104 = value_100.cells[value_103].get()
                        value_105 = value_104 == 69.0
                        value_98 = value_105
                    value_90 = value_98
                if value_90:
                    try:
                        value_106 = local_t2p_l4020_efd975959a_4
                        value_107 = value_106 + 1.0
                        local_t2p_l4020_efd975959a_4 = value_107
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l4020_efd975959a_4
                        value_109 = local_t2p_l4019_610aa29589_2.get()
                        value_110 = value_108 < value_109
                        value_111 = value_110
                        if value_110:
                            value_112 = local_t2p_l4017_fed8cff19c_0.get()
                            _stmt_stack[-1].append(value_112)
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l4020_efd975959a_4
                            value_115 = value_114
                            if math.isnan(value_115):
                                value_115 = 0
                            elif math.isinf(value_115):
                                value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                            else:
                                value_115 = int(value_115)
                            value_116 = int(value_115) & ((1 << 64) - 1)
                            if value_116 < 0 or value_116 >= len(value_113.cells):
                                raise PortableFault(1, None)
                            value_117 = value_113.cells[value_116].get()
                            value_118 = value_117 == 43.0
                            value_119 = value_118
                            if not value_118:
                                value_120 = local_t2p_l4017_fed8cff19c_0.get()
                                _stmt_stack[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l4020_efd975959a_4
                                value_123 = value_122
                                if math.isnan(value_123):
                                    value_123 = 0
                                elif math.isinf(value_123):
                                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                else:
                                    value_123 = int(value_123)
                                value_124 = int(value_123) & ((1 << 64) - 1)
                                if value_124 < 0 or value_124 >= len(value_121.cells):
                                    raise PortableFault(1, None)
                                value_125 = value_121.cells[value_124].get()
                                value_126 = value_125 == 45.0
                                value_119 = value_126
                            value_111 = value_119
                        if value_111:
                            try:
                                value_127 = local_t2p_l4020_efd975959a_4
                                value_128 = value_127 + 1.0
                                local_t2p_l4020_efd975959a_4 = value_128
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
                        value_129 = local_t2p_l4020_efd975959a_4
                        local_t2p_l4025_1d416618bb_129 = value_129
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l4020_efd975959a_4
                                value_132 = local_t2p_l4019_610aa29589_2.get()
                                value_133 = value_131 < value_132
                                value_134 = value_133
                                if value_133:
                                    value_135 = local_t2p_l4017_fed8cff19c_0.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l4020_efd975959a_4
                                    value_138 = value_137
                                    if math.isnan(value_138):
                                        value_138 = 0
                                    elif math.isinf(value_138):
                                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                    else:
                                        value_138 = int(value_138)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    if value_139 < 0 or value_139 >= len(value_136.cells):
                                        raise PortableFault(1, None)
                                    value_140 = value_136.cells[value_139].get()
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_141)
                                    value_134 = value_142
                                value_143 = value_134
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_143:
                                break
                            try:
                                try:
                                    value_144 = local_t2p_l4020_efd975959a_4
                                    value_145 = value_144 + 1.0
                                    local_t2p_l4020_efd975959a_4 = value_145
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
                        value_146 = local_t2p_l4020_efd975959a_4
                        value_147 = local_t2p_l4025_1d416618bb_129
                        value_148 = value_146 == value_147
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = local_t2p_l4020_efd975959a_4
                value_150 = local_t2p_l4019_610aa29589_2.get()
                value_151 = value_149 == value_150
                return value_151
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

_linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf = False
def fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, local_t2p_l4044_0da2cf608d_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf"
    global _linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf, unit_4d89f1d7a209, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf = True
    with state._heap.frame(state, (local_t2p_l4044_0da2cf608d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l4044_0da2cf608d_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l4045_5e409b4d41_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l4045_5e409b4d41_5)
                    value_8 = value_7
                local_t2p_l4046_0a56d88530_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4046_0a56d88530_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4047_ae12ab8645_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l4046_0a56d88530_8
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l4048_38dac2b284_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l4047_ae12ab8645_9
                        value_18 = local_t2p_l4048_38dac2b284_15
                        value_19 = value_17 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l4046_0a56d88530_8
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l4047_ae12ab8645_9
                            value_24 = value_23
                            if math.isnan(value_24):
                                value_24 = 0
                            elif math.isinf(value_24):
                                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                            else:
                                value_24 = int(value_24)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            if value_25 < 0 or value_25 >= len(value_22.cells):
                                raise PortableFault(1, None)
                            value_26 = value_22.cells[value_25].get()
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_27)
                            value_20 = value_28
                        value_29 = value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_29:
                        break
                    try:
                        try:
                            value_30 = local_t2p_l4047_ae12ab8645_9
                            value_31 = value_30 + 1.0
                            local_t2p_l4047_ae12ab8645_9 = value_31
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
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l4048_38dac2b284_15
                        value_33 = local_t2p_l4047_ae12ab8645_9
                        value_34 = value_32 > value_33
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l4046_0a56d88530_8
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l4048_38dac2b284_15
                            value_39 = value_38 - 1.0
                            value_40 = value_39
                            if math.isnan(value_40):
                                value_40 = 0
                            elif math.isinf(value_40):
                                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                            else:
                                value_40 = int(value_40)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            if value_41 < 0 or value_41 >= len(value_37.cells):
                                raise PortableFault(1, None)
                            value_42 = value_37.cells[value_41].get()
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_43)
                            value_35 = value_44
                        value_45 = value_35
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_45:
                        break
                    try:
                        try:
                            value_46 = local_t2p_l4048_38dac2b284_15
                            value_47 = value_46 - 1.0
                            local_t2p_l4048_38dac2b284_15 = value_47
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
                value_48 = local_t2p_l4047_ae12ab8645_9
                value_49 = local_t2p_l4048_38dac2b284_15
                value_50 = value_48 == value_49
                if value_50:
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
                value_51 = local_t2p_l4048_38dac2b284_15
                value_52 = local_t2p_l4047_ae12ab8645_9
                value_53 = value_51 - value_52
                value_54 = value_53 > 2.0
                value_55 = value_54
                if value_54:
                    value_56 = local_t2p_l4046_0a56d88530_8
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l4047_ae12ab8645_9
                    value_59 = value_58
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_57.cells):
                        raise PortableFault(1, None)
                    value_61 = value_57.cells[value_60].get()
                    value_62 = value_61 == 48.0
                    value_55 = value_62
                if value_55:
                    try:
                        value_63 = local_t2p_l4046_0a56d88530_8
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        value_65 = local_t2p_l4047_ae12ab8645_9
                        value_66 = value_65 + 1.0
                        value_67 = value_66
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        if value_68 < 0 or value_68 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_69 = value_64.cells[value_68].get()
                        local_t2p_l4049_aa483124f8_69 = value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l4049_aa483124f8_69
                        value_72 = value_71 == 120.0
                        value_73 = value_72
                        if not value_72:
                            value_74 = local_t2p_l4049_aa483124f8_69
                            value_75 = value_74 == 88.0
                            value_73 = value_75
                        if value_73:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l4046_0a56d88530_8
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l4047_ae12ab8645_9
                                value_79 = value_78 + 2.0
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l4048_38dac2b284_15
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(16.0)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_77, value_80, value_82, value_83)
                                return value_84
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = local_t2p_l4049_aa483124f8_69
                        value_86 = value_85 == 111.0
                        value_87 = value_86
                        if not value_86:
                            value_88 = local_t2p_l4049_aa483124f8_69
                            value_89 = value_88 == 79.0
                            value_87 = value_89
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l4046_0a56d88530_8
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l4047_ae12ab8645_9
                                value_93 = value_92 + 2.0
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l4048_38dac2b284_15
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(8.0)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_91, value_94, value_96, value_97)
                                return value_98
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l4049_aa483124f8_69
                        value_100 = value_99 == 98.0
                        value_101 = value_100
                        if not value_100:
                            value_102 = local_t2p_l4049_aa483124f8_69
                            value_103 = value_102 == 66.0
                            value_101 = value_103
                        if value_101:
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l4046_0a56d88530_8
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l4047_ae12ab8645_9
                                value_107 = value_106 + 2.0
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l4048_38dac2b284_15
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(2.0)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_105, value_108, value_110, value_111)
                                return value_112
                            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l4046_0a56d88530_8
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l4047_ae12ab8645_9
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l4048_38dac2b284_15
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("Infinity")
                _stmt_stack[-1].append(value_119)
                value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_114, value_116, value_118, value_119)
                value_121 = value_120
                if not value_120:
                    value_122 = local_t2p_l4046_0a56d88530_8
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l4047_ae12ab8645_9
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l4048_38dac2b284_15
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell("+Infinity")
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_123, value_125, value_127, value_128)
                    value_121 = value_129
                if value_121:
                    try:
                        if 0.0 == 0.0:
                            value_130 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_130 = 1.0 / 0.0
                        return value_130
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
                value_131 = local_t2p_l4046_0a56d88530_8
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l4047_ae12ab8645_9
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l4048_38dac2b284_15
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("-Infinity")
                _stmt_stack[-1].append(value_137)
                value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_132, value_134, value_136, value_137)
                if value_138:
                    try:
                        value_139 = -(1.0)
                        if 0.0 == 0.0:
                            value_140 = float('nan') if value_139 == 0.0 or math.isnan(value_139) else math.copysign(float('inf'), value_139 * math.copysign(1.0, 0.0))
                        else:
                            value_140 = value_139 / 0.0
                        return value_140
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
                value_141 = local_t2p_l4046_0a56d88530_8
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l4047_ae12ab8645_9
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l4048_38dac2b284_15
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = fn_t2p_rt_core_ts_isDecimalLiteral_373266___0686f03ad5(state, value_142, value_144, value_146)
                value_148 = not (value_147)
                if value_148:
                    try:
                        if 0.0 == 0.0:
                            value_149 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_149 = 0.0 / 0.0
                        return value_149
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
                value_150 = local_t2p_l4046_0a56d88530_8
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150.get()
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l4047_ae12ab8645_9
                value_153 = value_152
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                value_155 = local_t2p_l4048_38dac2b284_15
                value_156 = value_155
                if math.isnan(value_156):
                    value_156 = 0
                elif math.isinf(value_156):
                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                else:
                    value_156 = int(value_156)
                value_157 = int(value_156) & ((1 << 64) - 1)
                if value_154 < 0 or value_157 < value_154 or value_157 > len(value_151.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_158 = _roots.keep(bytearray())
                for value_159 in range(value_154, value_157):
                    value_160 = _roots.keep(value_151.cells[value_159].get())
                    if not (0 <= value_160 <= 65535) or int(value_160) != value_160:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_161 = int(value_160)
                    value_158.append(value_161 & 255)
                    value_158.append(value_161 >> 8)
                try:
                    value_162 = value_158.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                if not _t2p_decimal_literal(value_162):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_163 = float(value_162)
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

_linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb = False
def fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb(state, local_t2p_l4050_2d7bb8fdf4_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb"
    global _linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb, unit_4d89f1d7a209, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb = True
    with state._heap.frame(state, (local_t2p_l4050_2d7bb8fdf4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l4050_2d7bb8fdf4_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l4051_1589f9db69_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l4051_1589f9db69_5)
                    value_8 = value_7
                local_t2p_l4052_00f392922b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4052_00f392922b_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4053_615b41ef54_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l4053_615b41ef54_9
                        value_12 = local_t2p_l4052_00f392922b_8
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_11 < value_16
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l4052_00f392922b_8
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l4053_615b41ef54_9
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
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_25)
                            value_18 = value_26
                        value_27 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l4053_615b41ef54_9
                            value_29 = value_28 + 1.0
                            local_t2p_l4053_615b41ef54_9 = value_29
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
            try:
                value_30 = local_t2p_l4053_615b41ef54_9
                local_t2p_l4054_4b1d3f9e9f_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l4054_4b1d3f9e9f_30
                value_33 = local_t2p_l4052_00f392922b_8
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_32 < value_37
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l4052_00f392922b_8
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l4054_4b1d3f9e9f_30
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
                    value_46 = value_45 == 43.0
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l4052_00f392922b_8
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l4054_4b1d3f9e9f_30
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
                        value_54 = value_53 == 45.0
                        value_47 = value_54
                    value_39 = value_47
                if value_39:
                    try:
                        value_55 = local_t2p_l4054_4b1d3f9e9f_30
                        value_56 = value_55 + 1.0
                        local_t2p_l4054_4b1d3f9e9f_30 = value_56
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
                value_57 = local_t2p_l4052_00f392922b_8
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l4054_4b1d3f9e9f_30
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l4054_4b1d3f9e9f_30
                value_62 = value_61 + 8.0
                value_63 = local_t2p_l4052_00f392922b_8
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = len(value_64.cells)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = float(value_66)
                value_68 = value_62 <= value_67
                if value_68:
                    value_70 = local_t2p_l4054_4b1d3f9e9f_30
                    value_71 = value_70 + 8.0
                    value_69 = value_71
                else:
                    value_72 = local_t2p_l4052_00f392922b_8
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_69 = value_76
                value_77 = _Cell(value_69)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("Infinity")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, value_58, value_60, value_77, value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l4052_00f392922b_8
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l4053_615b41ef54_9
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        if value_84 < 0 or value_84 >= len(value_81.cells):
                            raise PortableFault(1, None)
                        value_85 = value_81.cells[value_84].get()
                        value_86 = value_85 == 45.0
                        if value_86:
                            value_88 = -(1.0)
                            if 0.0 == 0.0:
                                value_89 = float('nan') if value_88 == 0.0 or math.isnan(value_88) else math.copysign(float('inf'), value_88 * math.copysign(1.0, 0.0))
                            else:
                                value_89 = value_88 / 0.0
                            value_87 = value_89
                        else:
                            if 0.0 == 0.0:
                                value_90 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                            else:
                                value_90 = 1.0 / 0.0
                            value_87 = value_90
                        return value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l4054_4b1d3f9e9f_30
                local_t2p_l4055_c0e4825ffe_91 = value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l4054_4b1d3f9e9f_30
                        value_94 = local_t2p_l4052_00f392922b_8
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = len(value_95.cells)
                        value_97 = int(value_96) & ((1 << 64) - 1)
                        value_98 = float(value_97)
                        value_99 = value_93 < value_98
                        value_100 = value_99
                        if value_99:
                            value_101 = local_t2p_l4052_00f392922b_8
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l4054_4b1d3f9e9f_30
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
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_107)
                            value_100 = value_108
                        value_109 = value_100
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_109:
                        break
                    try:
                        try:
                            value_110 = local_t2p_l4054_4b1d3f9e9f_30
                            value_111 = value_110 + 1.0
                            local_t2p_l4054_4b1d3f9e9f_30 = value_111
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
            try:
                value_112 = local_t2p_l4054_4b1d3f9e9f_30
                local_t2p_l4056_12623a10cc_112 = value_112
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l4054_4b1d3f9e9f_30
                value_115 = local_t2p_l4052_00f392922b_8
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = len(value_116.cells)
                value_118 = int(value_117) & ((1 << 64) - 1)
                value_119 = float(value_118)
                value_120 = value_114 < value_119
                value_121 = value_120
                if value_120:
                    value_122 = local_t2p_l4052_00f392922b_8
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122.get()
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l4054_4b1d3f9e9f_30
                    value_125 = value_124
                    if math.isnan(value_125):
                        value_125 = 0
                    elif math.isinf(value_125):
                        value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                    else:
                        value_125 = int(value_125)
                    value_126 = int(value_125) & ((1 << 64) - 1)
                    if value_126 < 0 or value_126 >= len(value_123.cells):
                        raise PortableFault(1, None)
                    value_127 = value_123.cells[value_126].get()
                    value_128 = value_127 == 46.0
                    value_121 = value_128
                if value_121:
                    try:
                        value_129 = local_t2p_l4054_4b1d3f9e9f_30
                        value_130 = value_129 + 1.0
                        local_t2p_l4054_4b1d3f9e9f_30 = value_130
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l4054_4b1d3f9e9f_30
                                value_132 = local_t2p_l4052_00f392922b_8
                                if value_132 is None:
                                    raise PortableFault(1, None)
                                value_133 = value_132.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = len(value_133.cells)
                                value_135 = int(value_134) & ((1 << 64) - 1)
                                value_136 = float(value_135)
                                value_137 = value_131 < value_136
                                value_138 = value_137
                                if value_137:
                                    value_139 = local_t2p_l4052_00f392922b_8
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = local_t2p_l4054_4b1d3f9e9f_30
                                    value_142 = value_141
                                    if math.isnan(value_142):
                                        value_142 = 0
                                    elif math.isinf(value_142):
                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                    else:
                                        value_142 = int(value_142)
                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                    if value_143 < 0 or value_143 >= len(value_140.cells):
                                        raise PortableFault(1, None)
                                    value_144 = value_140.cells[value_143].get()
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_145)
                                    value_138 = value_146
                                value_147 = value_138
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_147:
                                break
                            try:
                                try:
                                    value_148 = local_t2p_l4054_4b1d3f9e9f_30
                                    value_149 = value_148 + 1.0
                                    local_t2p_l4054_4b1d3f9e9f_30 = value_149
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
                        value_150 = local_t2p_l4054_4b1d3f9e9f_30
                        value_151 = local_t2p_l4055_c0e4825ffe_91
                        value_152 = value_151 + 1.0
                        value_153 = value_150 > value_152
                        value_154 = value_153
                        if not value_153:
                            value_155 = local_t2p_l4056_12623a10cc_112
                            value_156 = local_t2p_l4055_c0e4825ffe_91
                            value_157 = value_155 > value_156
                            value_154 = value_157
                        if value_154:
                            try:
                                value_158 = local_t2p_l4054_4b1d3f9e9f_30
                                local_t2p_l4056_12623a10cc_112 = value_158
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
                value_159 = local_t2p_l4056_12623a10cc_112
                value_160 = local_t2p_l4055_c0e4825ffe_91
                value_161 = value_159 == value_160
                value_162 = value_161
                if not value_161:
                    value_163 = local_t2p_l4056_12623a10cc_112
                    value_164 = local_t2p_l4055_c0e4825ffe_91
                    value_165 = value_164 + 1.0
                    value_166 = value_163 == value_165
                    value_167 = value_166
                    if value_166:
                        value_168 = local_t2p_l4052_00f392922b_8
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = local_t2p_l4055_c0e4825ffe_91
                        value_171 = value_170
                        if math.isnan(value_171):
                            value_171 = 0
                        elif math.isinf(value_171):
                            value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                        else:
                            value_171 = int(value_171)
                        value_172 = int(value_171) & ((1 << 64) - 1)
                        if value_172 < 0 or value_172 >= len(value_169.cells):
                            raise PortableFault(1, None)
                        value_173 = value_169.cells[value_172].get()
                        value_174 = value_173 == 46.0
                        value_167 = value_174
                    value_162 = value_167
                if value_162:
                    try:
                        if 0.0 == 0.0:
                            value_175 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_175 = 0.0 / 0.0
                        return value_175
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
                value_176 = local_t2p_l4056_12623a10cc_112
                value_177 = local_t2p_l4052_00f392922b_8
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                _stmt_stack[-1].append(value_178)
                value_179 = len(value_178.cells)
                value_180 = int(value_179) & ((1 << 64) - 1)
                value_181 = float(value_180)
                value_182 = value_176 < value_181
                value_183 = value_182
                if value_182:
                    value_184 = local_t2p_l4052_00f392922b_8
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184.get()
                    _stmt_stack[-1].append(value_185)
                    value_186 = local_t2p_l4056_12623a10cc_112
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
                    value_190 = value_189 == 101.0
                    value_191 = value_190
                    if not value_190:
                        value_192 = local_t2p_l4052_00f392922b_8
                        if value_192 is None:
                            raise PortableFault(1, None)
                        value_193 = value_192.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l4056_12623a10cc_112
                        value_195 = value_194
                        if math.isnan(value_195):
                            value_195 = 0
                        elif math.isinf(value_195):
                            value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                        else:
                            value_195 = int(value_195)
                        value_196 = int(value_195) & ((1 << 64) - 1)
                        if value_196 < 0 or value_196 >= len(value_193.cells):
                            raise PortableFault(1, None)
                        value_197 = value_193.cells[value_196].get()
                        value_198 = value_197 == 69.0
                        value_191 = value_198
                    value_183 = value_191
                if value_183:
                    try:
                        value_199 = local_t2p_l4056_12623a10cc_112
                        value_200 = value_199 + 1.0
                        local_t2p_l4057_35ee98e49d_200 = value_200
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l4057_35ee98e49d_200
                        value_203 = local_t2p_l4052_00f392922b_8
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = len(value_204.cells)
                        value_206 = int(value_205) & ((1 << 64) - 1)
                        value_207 = float(value_206)
                        value_208 = value_202 < value_207
                        value_209 = value_208
                        if value_208:
                            value_210 = local_t2p_l4052_00f392922b_8
                            if value_210 is None:
                                raise PortableFault(1, None)
                            value_211 = value_210.get()
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l4057_35ee98e49d_200
                            value_213 = value_212
                            if math.isnan(value_213):
                                value_213 = 0
                            elif math.isinf(value_213):
                                value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                            else:
                                value_213 = int(value_213)
                            value_214 = int(value_213) & ((1 << 64) - 1)
                            if value_214 < 0 or value_214 >= len(value_211.cells):
                                raise PortableFault(1, None)
                            value_215 = value_211.cells[value_214].get()
                            value_216 = value_215 == 43.0
                            value_217 = value_216
                            if not value_216:
                                value_218 = local_t2p_l4052_00f392922b_8
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _stmt_stack[-1].append(value_219)
                                value_220 = local_t2p_l4057_35ee98e49d_200
                                value_221 = value_220
                                if math.isnan(value_221):
                                    value_221 = 0
                                elif math.isinf(value_221):
                                    value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                else:
                                    value_221 = int(value_221)
                                value_222 = int(value_221) & ((1 << 64) - 1)
                                if value_222 < 0 or value_222 >= len(value_219.cells):
                                    raise PortableFault(1, None)
                                value_223 = value_219.cells[value_222].get()
                                value_224 = value_223 == 45.0
                                value_217 = value_224
                            value_209 = value_217
                        if value_209:
                            try:
                                value_225 = local_t2p_l4057_35ee98e49d_200
                                value_226 = value_225 + 1.0
                                local_t2p_l4057_35ee98e49d_200 = value_226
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
                        value_227 = local_t2p_l4057_35ee98e49d_200
                        local_t2p_l4058_cfe44d823d_227 = value_227
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l4057_35ee98e49d_200
                                value_230 = local_t2p_l4052_00f392922b_8
                                if value_230 is None:
                                    raise PortableFault(1, None)
                                value_231 = value_230.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = len(value_231.cells)
                                value_233 = int(value_232) & ((1 << 64) - 1)
                                value_234 = float(value_233)
                                value_235 = value_229 < value_234
                                value_236 = value_235
                                if value_235:
                                    value_237 = local_t2p_l4052_00f392922b_8
                                    if value_237 is None:
                                        raise PortableFault(1, None)
                                    value_238 = value_237.get()
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = local_t2p_l4057_35ee98e49d_200
                                    value_240 = value_239
                                    if math.isnan(value_240):
                                        value_240 = 0
                                    elif math.isinf(value_240):
                                        value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                                    else:
                                        value_240 = int(value_240)
                                    value_241 = int(value_240) & ((1 << 64) - 1)
                                    if value_241 < 0 or value_241 >= len(value_238.cells):
                                        raise PortableFault(1, None)
                                    value_242 = value_238.cells[value_241].get()
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_de618a50001c.fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, value_243)
                                    value_236 = value_244
                                value_245 = value_236
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_245:
                                break
                            try:
                                try:
                                    value_246 = local_t2p_l4057_35ee98e49d_200
                                    value_247 = value_246 + 1.0
                                    local_t2p_l4057_35ee98e49d_200 = value_247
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
                        value_248 = local_t2p_l4057_35ee98e49d_200
                        value_249 = local_t2p_l4058_cfe44d823d_227
                        value_250 = value_248 > value_249
                        if value_250:
                            try:
                                value_251 = local_t2p_l4057_35ee98e49d_200
                                local_t2p_l4056_12623a10cc_112 = value_251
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
                value_252 = local_t2p_l4052_00f392922b_8
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252.get()
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l4053_615b41ef54_9
                value_255 = value_254
                if math.isnan(value_255):
                    value_255 = 0
                elif math.isinf(value_255):
                    value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                else:
                    value_255 = int(value_255)
                value_256 = int(value_255) & ((1 << 64) - 1)
                value_257 = local_t2p_l4056_12623a10cc_112
                value_258 = value_257
                if math.isnan(value_258):
                    value_258 = 0
                elif math.isinf(value_258):
                    value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                else:
                    value_258 = int(value_258)
                value_259 = int(value_258) & ((1 << 64) - 1)
                if value_256 < 0 or value_259 < value_256 or value_259 > len(value_253.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_260 = _roots.keep(bytearray())
                for value_261 in range(value_256, value_259):
                    value_262 = _roots.keep(value_253.cells[value_261].get())
                    if not (0 <= value_262 <= 65535) or int(value_262) != value_262:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_263 = int(value_262)
                    value_260.append(value_263 & 255)
                    value_260.append(value_263 >> 8)
                try:
                    value_264 = value_260.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                if not _t2p_decimal_literal(value_264):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_265 = float(value_264)
                return value_265
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1 = False
def fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1(state, local_t2p_l4083_183ff34114_0, local_t2p_l4084_e120cd5edc_1):
    "Generated function: fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1"
    global _linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1 = True
    with state._heap.frame(state, (local_t2p_l4083_183ff34114_0, local_t2p_l4084_e120cd5edc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4084_e120cd5edc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141(state, value_7)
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

_linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33 = False
def fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, local_t2p_l4124_75a8497273_0, local_t2p_l4125_91372ee6be_1):
    "Generated function: fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33"
    global _linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33 = True
    with state._heap.frame(state, (local_t2p_l4124_75a8497273_0, local_t2p_l4125_91372ee6be_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4124_75a8497273_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4125_91372ee6be_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_6, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l4126_930318b9f3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l4126_930318b9f3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4126_930318b9f3_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4126_930318b9f3_11
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = local_t2p_l4124_75a8497273_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = local_t2p_l4125_91372ee6be_1.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = value_22 + value_25
                value_27 = value_19 + value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_16, value_28)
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

_linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec = False
def fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec(state, local_t2p_l4325_b5aa6e0875_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec"
    global _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec = True
    with state._heap.frame(state, (local_t2p_l4325_b5aa6e0875_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l4325_b5aa6e0875_0.get()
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

_linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a = False
def fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a"
    global _linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.get()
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
                state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.value = True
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
                                    value_4 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.get()
                                    value_5 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.get()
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
                                            value_12 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.get()
                                            if value_12 is None:
                                                raise PortableFault(1, None)
                                            value_13 = value_12.get()
                                            value_14 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.get()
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
                                            local_t2p_l4333_0d107f8b4b_17 = value_17
                                            _roots.scopes[-1].append(local_t2p_l4333_0d107f8b4b_17)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_19 = None
                                            try:
                                                value_21 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.get()
                                                _stmt_stack[-1].append(value_21)
                                                if value_21 is None:
                                                    raise PortableFault(1, None)
                                                value_22 = value_21.get()
                                                _stmt_stack[-1].append(value_22)
                                                value_20 = value_22
                                            except PortableFault as value_23:
                                                value_19 = value_23
                                                value_20 = None
                                            value_24 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.get()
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
                                                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state)
                                                def clone():
                                                    return value_27()
                                                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de), (state, ))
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
                                            value_29 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.get()
                                            value_30 = value_29 + 1.0
                                            state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.value = value_30
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_31 = local_t2p_l4333_0d107f8b4b_17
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
                                value_33 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.get()
                                value_34 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.get()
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
                                                    local_t2p_l4334_786f59896d_41 = _roots.bind(_Cell(value_41))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_43 = _roots.keep(local_t2p_l4334_786f59896d_41)
                                                value_44 = value_43
                                            return value_44
                                        value_45 = _roots.keep(value_40())
                                        state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.value = value_45
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.value = 0.0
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
                                state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.value = False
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

_linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5 = False
def fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5 = True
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
                value_3 = _Cell("String.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689 = False
def fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66(state)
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

_linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef = False
def fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef(state):
    "Generated function: fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef"
    global _linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathGlobalCache_15117___i_9074ca24ef = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe = False
def fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe(state):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe"
    global _linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isFiniteCache_15488___ini_e2ec41dcbe = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1 = False
def fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_ca6e2e78b1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72 = False
def fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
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

_linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff = False
def fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff(state):
    "Generated function: fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff"
    global _linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff = True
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

def fn_t2p_rt_core_ts_sourceDerivedClasses_8620_7798f92004(state):
    "Generated function: fn_t2p_rt_core_ts_sourceDerivedClasses_8620_7798f92004"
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

def fn_t2p_rt_core_ts_symbolRegistry_116243___i_735f440b03(state):
    "Generated function: fn_t2p_rt_core_ts_symbolRegistry_116243___i_735f440b03"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71366_6d81be11c9_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71366_6d81be11c9_1)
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

def fn_t2p_rt_core_ts_indexedUnits_162180___ini_58daf0c713(state):
    "Generated function: fn_t2p_rt_core_ts_indexedUnits_162180___ini_58daf0c713"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71368_d2b8bb5e02_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71368_d2b8bb5e02_1)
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

_linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2 = False
def fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2"
    global _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("toString")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(0.0)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_1, value_2, value_5)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422 = False
def fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b = False
def fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298 = False
def fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43 = False
def fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_274660____bc07410614(state)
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

def fn_t2p_rt_core_ts_realmJobFinalizers_404650_51b8e44f86(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobFinalizers_404650_51b8e44f86"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71377_c3c3c2e6c4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71377_c3c3c2e6c4_1)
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

def fn_t2p_rt_core_ts_t2p_top_408730_done___ini_406a7538be(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408730_done___ini_406a7538be"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_408730____aa27e3c4a5(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0493fb2fe2(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0493fb2fe2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3207268410 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3207268410(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3207268410"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3207268410, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3207268410:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3207268410 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_moduleFunctionNames_71291_aa1cf32310(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_697da4d3a9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_697da4d3a9(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_697da4d3a9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_697da4d3a9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_697da4d3a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_697da4d3a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7b93fea94f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7b93fea94f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_sourceDerivedClasses_8620_7798f92004(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d74813ae24 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d74813ae24(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d74813ae24"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d74813ae24, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d74813ae24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d74813ae24 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f254b35ba = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f254b35ba(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f254b35ba"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f254b35ba, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f254b35ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f254b35ba = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_51b5cfc6d9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_51b5cfc6d9(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_51b5cfc6d9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_51b5cfc6d9, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_51b5cfc6d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_51b5cfc6d9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_joiningArrays_198200___in_906370a133(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79c5a89009 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79c5a89009(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79c5a89009"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79c5a89009, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79c5a89009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79c5a89009 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4eec2b7708 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4eec2b7708(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4eec2b7708"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4eec2b7708, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4eec2b7708:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4eec2b7708 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1ae738a939 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1ae738a939(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1ae738a939"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1ae738a939, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1ae738a939:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1ae738a939 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e7f8aebb00 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e7f8aebb00(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e7f8aebb00"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e7f8aebb00, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e7f8aebb00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e7f8aebb00 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bfd6934d2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bfd6934d2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bfd6934d2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bfd6934d2, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bfd6934d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bfd6934d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aab41c0ca9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aab41c0ca9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aab41c0ca9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aab41c0ca9, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aab41c0ca9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aab41c0ca9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ca887690c7 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ca887690c7(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ca887690c7"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ca887690c7, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ca887690c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ca887690c7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_nextCollectionHash_303859_909d4de066(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e47f3694d4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e47f3694d4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e47f3694d4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e47f3694d4, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e47f3694d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e47f3694d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d(state)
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
