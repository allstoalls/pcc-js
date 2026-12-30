# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0 = False
def fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0(state, local_t2p_l56_3eec12e389_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0"
    global _linked_fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l56_3eec12e389_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = value_4 + 1.0
                local_t2p_l57_b6d032597d_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l57_b6d032597d_5
                local_t2p_l58_6c79e4146d_7 = value_7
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
                        value_9 = local_t2p_l57_b6d032597d_5
                        value_10 = local_t2p_l56_3eec12e389_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_9 < value_16
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l56_3eec12e389_0.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            _stmt_stack[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l57_b6d032597d_5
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
                            value_28 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_27)
                            value_18 = value_28
                        value_29 = value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_30 = local_t2p_l57_b6d032597d_5
                            value_31 = value_30 + 1.0
                            local_t2p_l57_b6d032597d_5 = value_31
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
                value_32 = local_t2p_l57_b6d032597d_5
                value_33 = local_t2p_l58_6c79e4146d_7
                value_34 = value_32 == value_33
                if value_34:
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
                value_35 = local_t2p_l57_b6d032597d_5
                value_36 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = len(value_39.cells)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_35 < value_42
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l56_3eec12e389_0.get()
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                    _stmt_stack[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l57_b6d032597d_5
                    value_50 = value_49
                    if math.isnan(value_50):
                        value_50 = 0
                    elif math.isinf(value_50):
                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                    else:
                        value_50 = int(value_50)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    if value_51 < 0 or value_51 >= len(value_48.cells):
                        raise PortableFault(1, None)
                    value_52 = value_48.cells[value_51].get()
                    value_53 = value_52 == 44.0
                    value_44 = value_53
                if value_44:
                    try:
                        value_54 = local_t2p_l57_b6d032597d_5
                        value_55 = value_54 + 1.0
                        local_t2p_l57_b6d032597d_5 = value_55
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
                                value_56 = local_t2p_l57_b6d032597d_5
                                value_57 = local_t2p_l56_3eec12e389_0.get()
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = len(value_60.cells)
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                value_63 = float(value_62)
                                value_64 = value_56 < value_63
                                value_65 = value_64
                                if value_64:
                                    value_66 = local_t2p_l56_3eec12e389_0.get()
                                    _stmt_stack[-1].append(value_66)
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l57_b6d032597d_5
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
                                    value_75 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_74)
                                    value_65 = value_75
                                value_76 = value_65
                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_77 = local_t2p_l57_b6d032597d_5
                                    value_78 = value_77 + 1.0
                                    local_t2p_l57_b6d032597d_5 = value_78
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
            try:
                value_79 = local_t2p_l57_b6d032597d_5
                value_80 = local_t2p_l56_3eec12e389_0.get()
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                value_84 = len(value_83.cells)
                value_85 = int(value_84) & ((1 << 64) - 1)
                value_86 = float(value_85)
                value_87 = value_79 < value_86
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l56_3eec12e389_0.get()
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    value_93 = local_t2p_l57_b6d032597d_5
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
                    value_97 = value_96 == 125.0
                    value_88 = value_97
                return value_88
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

_linked_fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142 = False
def fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142(state, local_t2p_l199_7c77063e68_0):
    "Generated function: fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142"
    global _linked_fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142, unit_74a9ef478e7d, unit_8464c6923070, unit_851cbb19034b, unit_881de94e997a, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e9a86ac3d944, unit_efc399a19347, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142 = True
    with state._heap.frame(state, (local_t2p_l199_7c77063e68_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l199_7c77063e68_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l199_7c77063e68_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8464c6923070.fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, value_15, value_20, value_21)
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
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66(state, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l200_41909c15b8_25 = value_25
                _roots.scopes[-1].append(local_t2p_l200_41909c15b8_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l200_41909c15b8_25
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 > 0.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l200_41909c15b8_25
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, value_34, value_36, value_37)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_40)
                local_t2p_l201_6cec617665_41 = value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l201_6cec617665_41
                value_44 = value_43 >= 49.0
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l201_6cec617665_41
                    value_47 = value_46 <= 57.0
                    value_45 = value_47
                if value_45:
                    try:
                        value_48 = local_t2p_l199_7c77063e68_0.get()
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                        local_t2p_l202_29620d5fd4_50 = value_50
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_number_8333____30f16e07ef(state, value_53)
                        local_t2p_l203_4e0e49947a_54 = value_54
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l203_4e0e49947a_54
                        value_57 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                        _stmt_stack[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = len(value_60.cells)
                        value_62 = int(value_61) & ((1 << 64) - 1)
                        value_63 = float(value_62)
                        value_64 = value_56 < value_63
                        if value_64:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_65 = local_t2p_l199_7c77063e68_0.get()
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = (value_66._fields[4].get() if value_66._addressed & (1 << 4) else value_66._fields[4])
                                        if value_67:
                                            value_68 = 18.0
                                        else:
                                            value_68 = 10.0
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = local_t2p_l203_4e0e49947a_54
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _roots.keep(_Vector([value_69, value_71], 2))
                                        local_t2p_l204_5d2babe075_72 = _roots.bind(_Cell(value_72))
                                    value_74 = _roots.keep(local_t2p_l204_5d2babe075_72)
                                    value_75 = value_74
                                _roots.operands[0].append(value_75)
                                return value_75
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_76 = None
                        try:
                            value_78 = local_t2p_l199_7c77063e68_0.get()
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            value_77 = value_79
                        except PortableFault as value_80:
                            value_76 = value_80
                            value_77 = None
                        value_81 = local_t2p_l202_29620d5fd4_50
                        if value_76 is not None:
                            raise value_76
                        value_77._cell(1).value = value_81
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_82)
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = (value_83._fields[2].get() if value_83._addressed & (1 << 2) else value_83._fields[2])
                        if value_84:
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l199_7c77063e68_0.get()
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_86, value_87)
                                _stmt_stack[-1].append(value_88)
                                _roots.operands[0].append(value_88)
                                return value_88
                            except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_89 = local_t2p_l201_6cec617665_41
                value_90 = value_89 == 107.0
                value_91 = value_90
                if value_90:
                    value_92 = local_t2p_l199_7c77063e68_0.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hasNames_25219____e5ab72e321(state, value_93)
                    value_91 = value_94
                if value_91:
                    try:
                        value_95 = None
                        try:
                            value_97 = local_t2p_l199_7c77063e68_0.get()
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97.get()
                            value_96 = value_98
                        except PortableFault as value_99:
                            value_95 = value_99
                            value_96 = None
                        value_100 = local_t2p_l199_7c77063e68_0.get()
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                        value_103 = value_102 + 1.0
                        if value_95 is not None:
                            raise value_95
                        value_96._cell(1).value = value_103
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(60.0)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_105, value_106)
                        value_108 = not (value_107)
                        if value_108:
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l199_7c77063e68_0.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell("Invalid named reference")
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_110, value_111)
                                _stmt_stack[-1].append(value_112)
                                _roots.operands[0].append(value_112)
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
                    try:
                        value_113 = local_t2p_l199_7c77063e68_0.get()
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                        local_t2p_l205_1523613f66_115 = value_115
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_117 = local_t2p_l199_7c77063e68_0.get()
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                                value_120 = local_t2p_l199_7c77063e68_0.get()
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                value_124 = len(value_123.cells)
                                value_125 = int(value_124) & ((1 << 64) - 1)
                                value_126 = float(value_125)
                                value_127 = value_119 < value_126
                                value_128 = value_127
                                if value_127:
                                    value_129 = local_t2p_l199_7c77063e68_0.get()
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    value_133 = local_t2p_l199_7c77063e68_0.get()
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    value_135 = (value_134._fields[1].get() if value_134._addressed & (1 << 1) else value_134._fields[1])
                                    value_136 = value_135
                                    if math.isnan(value_136):
                                        value_136 = 0
                                    elif math.isinf(value_136):
                                        value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                                    else:
                                        value_136 = int(value_136)
                                    value_137 = int(value_136) & ((1 << 64) - 1)
                                    if value_137 < 0 or value_137 >= len(value_132.cells):
                                        raise PortableFault(1, None)
                                    value_138 = value_132.cells[value_137].get()
                                    value_139 = value_138 != 62.0
                                    value_128 = value_139
                                value_140 = value_128
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_140:
                                break
                            try:
                                try:
                                    value_141 = None
                                    try:
                                        value_143 = local_t2p_l199_7c77063e68_0.get()
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        value_142 = value_144
                                    except PortableFault as value_145:
                                        value_141 = value_145
                                        value_142 = None
                                    value_146 = local_t2p_l199_7c77063e68_0.get()
                                    if value_146 is None:
                                        raise PortableFault(1, None)
                                    value_147 = value_146.get()
                                    value_148 = (value_147._fields[1].get() if value_147._addressed & (1 << 1) else value_147._fields[1])
                                    value_149 = value_148 + 1.0
                                    if value_141 is not None:
                                        raise value_141
                                    value_142._cell(1).value = value_149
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
                        value_150 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l205_1523613f66_115
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_154)
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758(state, value_151, value_153, value_157)
                        local_t2p_l206_5d7f623191_158 = value_158
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_160 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(62.0)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_161, value_162)
                        value_164 = not (value_163)
                        if value_164:
                            _stmt_stack.append([])
                            try:
                                value_165 = local_t2p_l199_7c77063e68_0.get()
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell("Invalid named reference")
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_166, value_167)
                                _stmt_stack[-1].append(value_168)
                                _roots.operands[0].append(value_168)
                                return value_168
                            except (_Return, _Thrown) as _stmt_error:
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
                        try:
                            local_t2p_l207_f203ca8f52_168 = 1.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_170 = local_t2p_l207_f203ca8f52_168
                                    value_171 = local_t2p_l199_7c77063e68_0.get()
                                    if value_171 is None:
                                        raise PortableFault(1, None)
                                    value_172 = value_171.get()
                                    value_173 = (value_172._fields[8].get() if value_172._addressed & (1 << 8) else value_172._fields[8])
                                    if value_173 is None:
                                        raise PortableFault(1, None)
                                    value_174 = value_173.get()
                                    value_175 = len(value_174.cells)
                                    value_176 = int(value_175) & ((1 << 64) - 1)
                                    value_177 = float(value_176)
                                    value_178 = value_170 < value_177
                                    value_179 = value_178
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_179:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_180 = local_t2p_l199_7c77063e68_0.get()
                                        _stmt_stack[-1].append(value_180)
                                        if value_180 is None:
                                            raise PortableFault(1, None)
                                        value_181 = value_180.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = (value_181._fields[8].get() if value_181._addressed & (1 << 8) else value_181._fields[8])
                                        _stmt_stack[-1].append(value_182)
                                        if value_182 is None:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = local_t2p_l207_f203ca8f52_168
                                        value_185 = value_184
                                        if math.isnan(value_185):
                                            value_185 = 0
                                        elif math.isinf(value_185):
                                            value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                                        else:
                                            value_185 = int(value_185)
                                        value_186 = int(value_185) & ((1 << 64) - 1)
                                        if value_186 < 0 or value_186 >= len(value_183.cells):
                                            raise PortableFault(1, None)
                                        value_187 = value_183.cells[value_186].get()
                                        value_188 = local_t2p_l206_5d7f623191_158
                                        value_189 = value_187 == value_188
                                        if value_189:
                                            def value_190():
                                                nonlocal local_t2p_l201_6cec617665_41, local_t2p_l205_1523613f66_115, local_t2p_l206_5d7f623191_158, local_t2p_l207_f203ca8f52_168
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_191 = local_t2p_l199_7c77063e68_0.get()
                                                            _stmt_stack[-1].append(value_191)
                                                            if value_191 is None:
                                                                raise PortableFault(1, None)
                                                            value_192 = value_191.get()
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = (value_192._fields[4].get() if value_192._addressed & (1 << 4) else value_192._fields[4])
                                                            if value_193:
                                                                value_194 = 18.0
                                                            else:
                                                                value_194 = 10.0
                                                            value_195 = _Cell(value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = local_t2p_l207_f203ca8f52_168
                                                            value_197 = _Cell(value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = _roots.keep(_Vector([value_195, value_197], 2))
                                                            local_t2p_l208_22c452a454_198 = _roots.bind(_Cell(value_198))
                                                        value_200 = _roots.keep(local_t2p_l208_22c452a454_198)
                                                        value_201 = value_200
                                                    _roots.operands[0].append(value_201)
                                                    return (value_201,)
                                            _forwarded = value_190()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_202 = local_t2p_l207_f203ca8f52_168
                                        value_203 = value_202 + 1.0
                                        local_t2p_l207_f203ca8f52_168 = value_203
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
                        value_204 = local_t2p_l199_7c77063e68_0.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("Invalid named capture referenced")
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_205, value_206)
                        _stmt_stack[-1].append(value_207)
                        _roots.operands[0].append(value_207)
                        return value_207
                    except (_Return, _Thrown) as _stmt_error:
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
                value_208 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(False)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_efc399a19347.fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930(state, value_211, value_212)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_literal_16506____45a8afff05(state, value_209, value_214)
                _stmt_stack[-1].append(value_215)
                _roots.operands[0].append(value_215)
                return value_215
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_compileRegExp_31531____61c7319f9e = False
def fn_t2p_rt_regexp_ts_compileRegExp_31531____61c7319f9e(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1):
    "Generated function: fn_t2p_rt_regexp_ts_compileRegExp_31531____61c7319f9e"
    global _linked_fn_t2p_rt_regexp_ts_compileRegExp_31531____61c7319f9e, unit_d79bc5f7d0bd, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_compileRegExp_31531____61c7319f9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_compileRegExp_31531____61c7319f9e = True
    with state._heap.frame(state, (local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l271_bf8de92c10_0.get()
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l272_de3e04135b_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe(state, value_6, value_8)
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791 = False
def fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791(state, local_t2p_l517_0d317d136f_0, local_t2p_l518_0660c091ee_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791 = True
    with state._heap.frame(state, (local_t2p_l517_0d317d136f_0, local_t2p_l518_0660c091ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l518_0660c091ee_1.get()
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
                    value_10 = local_t2p_l518_0660c091ee_1.get()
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
                local_t2p_l519_8cffd8b1b1_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l517_0d317d136f_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l520_24a0ed1c81_22 = value_22
                _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = 0.0
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                local_t2p_l521_fb7dbd9e24_25 = value_25
                _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l520_24a0ed1c81_22
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l521_fb7dbd9e24_25
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_28, value_30)
                value_32 = not (value_31)
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l517_0d317d136f_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l521_fb7dbd9e24_25
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_34, value_35, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l517_0d317d136f_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l519_8cffd8b1b1_17
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_40, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l522_60f1e343f3_43 = value_43
                _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l517_0d317d136f_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l520_24a0ed1c81_22
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_49, value_51)
                value_53 = not (value_52)
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l517_0d317d136f_0.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l520_24a0ed1c81_22
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_55, value_56, value_58)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l522_60f1e343f3_43
                value_61 = value_60.tag
                value_62 = value_61 == 1
                if value_62:
                    try:
                        value_63 = -(1.0)
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                        _roots.operands[0].append(value_65)
                        return value_65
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
                value_66 = local_t2p_l522_60f1e343f3_43
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("index")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02 = False
def fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02(state, local_t2p_l583_86a49d153c_0, local_t2p_l584_57f02854f9_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_74a9ef478e7d, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_efc399a19347, unit_f3e69b8f1871, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02 = True
    with state._heap.frame(state, (local_t2p_l583_86a49d153c_0, local_t2p_l584_57f02854f9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l584_57f02854f9_1.get()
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
                    value_10 = local_t2p_l584_57f02854f9_1.get()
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
                local_t2p_l585_ac66cdd81c_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l583_86a49d153c_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_regExpSpecies_52915____ed48d05ce8(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l586_d888c7611e_21 = value_21
                _roots.scopes[-1].append(local_t2p_l586_d888c7611e_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l583_86a49d153c_0.get()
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
                local_t2p_l587_ef53ba7415_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l587_ef53ba7415_28
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(117.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, value_31, value_32)
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l587_ef53ba7415_28
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(118.0)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, value_36, value_37)
                    value_34 = value_38
                local_t2p_l588_bc059e6636_38 = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l586_d888c7611e_21
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l583_86a49d153c_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l587_ef53ba7415_28
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(121.0)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, value_45, value_46)
                        if value_47:
                            value_49 = local_t2p_l587_ef53ba7415_28
                            value_48 = value_49
                        else:
                            value_50 = local_t2p_l587_ef53ba7415_28
                            value_51 = value_50 + "y"
                            value_48 = value_51
                        value_52 = value_48
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _roots.keep(_Vector([value_43, value_54], 2))
                        local_t2p_l589_4a5b73129b_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l589_4a5b73129b_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_41, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l590_c8a82b8591_60 = value_60
                _roots.scopes[-1].append(local_t2p_l590_c8a82b8591_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l584_57f02854f9_1.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_66 > 1.0
                if value_67:
                    value_69 = local_t2p_l584_57f02854f9_1.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    _stmt_stack[-1].append(value_70)
                    value_71 = 1.0
                    if math.isnan(value_71):
                        value_71 = 0
                    elif math.isinf(value_71):
                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                    else:
                        value_71 = int(value_71)
                    value_72 = int(value_71) & ((1 << 64) - 1)
                    if value_72 < 0 or value_72 >= len(value_70.cells):
                        raise PortableFault(1, None)
                    value_73 = value_70.cells[value_72].get()
                    _stmt_stack[-1].append(value_73)
                    value_68 = value_73
                else:
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_74)
                    value_68 = value_74
                local_t2p_l591_f4ccb114d8_74 = value_68
                _roots.scopes[-1].append(local_t2p_l591_f4ccb114d8_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l591_f4ccb114d8_74
                value_77 = value_76.tag
                value_78 = value_77 == 0
                if value_78:
                    value_79 = 4294967295.0
                else:
                    value_80 = local_t2p_l591_f4ccb114d8_74
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_81)
                    value_79 = value_82
                local_t2p_l592_8741627745_82 = value_79
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_84 = local_t2p_l585_ac66cdd81c_17
                        value_85 = value_84.encode('utf-16-le')
                        def value_86(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_87 = value_86(value_85)
                        local_t2p_l593_49880a0aff_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l593_49880a0aff_87)
                    value_90 = value_89
                local_t2p_l594_2eb9e74e20_90 = value_90
                _roots.scopes[-1].append(local_t2p_l594_2eb9e74e20_90)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l595_702cd2a90c_92 = _roots.bind(_Cell(value_92))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = _roots.keep(local_t2p_l595_702cd2a90c_92)
                    value_95 = value_94
                local_t2p_l596_a29b823e1a_95 = _roots.bind(_Cell(value_95))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l592_8741627745_82
                value_98 = value_97 == 0.0
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l596_a29b823e1a_95.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_100)
                        _stmt_stack[-1].append(value_101)
                        _roots.operands[0].append(value_101)
                        return value_101
                    except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l594_2eb9e74e20_90
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102.get()
                _stmt_stack[-1].append(value_103)
                value_104 = len(value_103.cells)
                value_105 = int(value_104) & ((1 << 64) - 1)
                value_106 = float(value_105)
                value_107 = value_106 == 0.0
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l590_c8a82b8591_60
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l585_ac66cdd81c_17
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_109, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = value_112.tag
                        value_114 = value_113 == 1
                        if value_114:
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l596_a29b823e1a_95.get()
                                _stmt_stack[-1].append(value_115)
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l585_ac66cdd81c_17
                                value_118 = value_117
                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                _stmt_stack[-1].append(value_119)
                                value_120 = value_116.capacity
                                try:
                                    value_116.cells.append(_Cell(value_119))
                                    value_121 = len(value_116.cells)
                                    value_116.capacity = value_120 if value_121 <= value_120 else max(value_121, max(1, value_120 * 2))
                                    if value_116.capacity != value_120:
                                        value_116.owner = object()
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
                        value_122 = local_t2p_l596_a29b823e1a_95.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_123)
                        _stmt_stack[-1].append(value_124)
                        _roots.operands[0].append(value_124)
                        return value_124
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l597_1c17ea01e4_124 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l598_9c43c683aa_125 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_127 = local_t2p_l598_9c43c683aa_125
                        value_128 = local_t2p_l594_2eb9e74e20_90
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_129 = value_128.get()
                        value_130 = len(value_129.cells)
                        value_131 = int(value_130) & ((1 << 64) - 1)
                        value_132 = float(value_131)
                        value_133 = value_127 < value_132
                        value_134 = value_133
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_134:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l590_c8a82b8591_60
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell("lastIndex")
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l598_9c43c683aa_125
                                value_139 = value_138
                                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_139,))
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_136, value_137, value_141)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l590_c8a82b8591_60
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l585_ac66cdd81c_17
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_144, value_146)
                                _stmt_stack[-1].append(value_147)
                                local_t2p_l599_5709d435a3_147 = _roots.bind(_Cell(value_147))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_149 = local_t2p_l599_5709d435a3_147.get()
                                _stmt_stack[-1].append(value_149)
                                value_150 = value_149.tag
                                value_151 = value_150 == 1
                                if value_151:
                                    _stmt_stack.append([])
                                    try:
                                        value_152 = local_t2p_l594_2eb9e74e20_90
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = local_t2p_l598_9c43c683aa_125
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = local_t2p_l588_bc059e6636_38
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3(state, value_153, value_155, value_157)
                                        local_t2p_l598_9c43c683aa_125 = value_158
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_159 = local_t2p_l590_c8a82b8591_60
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell("lastIndex")
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_160, value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_163)
                                local_t2p_l600_fe6a3b0fe8_164 = value_164
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_166 = local_t2p_l600_fe6a3b0fe8_164
                                value_167 = local_t2p_l594_2eb9e74e20_90
                                if value_167 is None:
                                    raise PortableFault(1, None)
                                value_168 = value_167.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = len(value_168.cells)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                value_171 = float(value_170)
                                value_172 = value_166 > value_171
                                if value_172:
                                    try:
                                        value_173 = local_t2p_l594_2eb9e74e20_90
                                        if value_173 is None:
                                            raise PortableFault(1, None)
                                        value_174 = value_173.get()
                                        value_175 = len(value_174.cells)
                                        value_176 = int(value_175) & ((1 << 64) - 1)
                                        value_177 = float(value_176)
                                        local_t2p_l600_fe6a3b0fe8_164 = value_177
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
                                value_178 = local_t2p_l600_fe6a3b0fe8_164
                                value_179 = local_t2p_l597_1c17ea01e4_124
                                value_180 = value_178 == value_179
                                if value_180:
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l594_2eb9e74e20_90
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = local_t2p_l598_9c43c683aa_125
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = local_t2p_l588_bc059e6636_38
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3(state, value_182, value_184, value_186)
                                        local_t2p_l598_9c43c683aa_125 = value_187
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_188 = local_t2p_l596_a29b823e1a_95.get()
                                _stmt_stack[-1].append(value_188)
                                if value_188 is None:
                                    raise PortableFault(1, None)
                                value_189 = value_188.get()
                                _stmt_stack[-1].append(value_189)
                                value_190 = local_t2p_l594_2eb9e74e20_90
                                if value_190 is None:
                                    raise PortableFault(1, None)
                                value_191 = value_190.get()
                                _stmt_stack[-1].append(value_191)
                                value_192 = local_t2p_l597_1c17ea01e4_124
                                value_193 = value_192
                                if math.isnan(value_193):
                                    value_193 = 0
                                elif math.isinf(value_193):
                                    value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                else:
                                    value_193 = int(value_193)
                                value_194 = int(value_193) & ((1 << 64) - 1)
                                value_195 = local_t2p_l598_9c43c683aa_125
                                value_196 = value_195
                                if math.isnan(value_196):
                                    value_196 = 0
                                elif math.isinf(value_196):
                                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                else:
                                    value_196 = int(value_196)
                                value_197 = int(value_196) & ((1 << 64) - 1)
                                if value_194 < 0 or value_197 < value_194 or value_197 > len(value_191.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_198 = _roots.keep(bytearray())
                                for value_199 in range(value_194, value_197):
                                    value_200 = _roots.keep(value_191.cells[value_199].get())
                                    if not (0 <= value_200 <= 65535) or int(value_200) != value_200:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_201 = int(value_200)
                                    value_198.append(value_201 & 255)
                                    value_198.append(value_201 >> 8)
                                try:
                                    value_202 = value_198.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_203 = value_202
                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                _stmt_stack[-1].append(value_204)
                                value_205 = value_189.capacity
                                try:
                                    value_189.cells.append(_Cell(value_204))
                                    value_206 = len(value_189.cells)
                                    value_189.capacity = value_205 if value_206 <= value_205 else max(value_206, max(1, value_205 * 2))
                                    if value_189.capacity != value_205:
                                        value_189.owner = object()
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
                                value_207 = local_t2p_l596_a29b823e1a_95.get()
                                _stmt_stack[-1].append(value_207)
                                if value_207 is None:
                                    raise PortableFault(1, None)
                                value_208 = value_207.get()
                                _stmt_stack[-1].append(value_208)
                                value_209 = len(value_208.cells)
                                value_210 = int(value_209) & ((1 << 64) - 1)
                                value_211 = float(value_210)
                                value_212 = local_t2p_l592_8741627745_82
                                value_213 = value_211 == value_212
                                if value_213:
                                    _stmt_stack.append([])
                                    try:
                                        value_214 = local_t2p_l596_a29b823e1a_95.get()
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_215)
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
                            try:
                                value_217 = local_t2p_l600_fe6a3b0fe8_164
                                local_t2p_l597_1c17ea01e4_124 = value_217
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_218 = local_t2p_l599_5709d435a3_147.get()
                                _stmt_stack[-1].append(value_218)
                                value_219 = _Cell(value_218)
                                _stmt_stack[-1].append(value_219)
                                value_220 = _Cell("length")
                                _stmt_stack[-1].append(value_220)
                                value_221 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_219, value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_222)
                                local_t2p_l601_17bd24895f_223 = value_223
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l602_35ad8f350d_224 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_226 = local_t2p_l602_35ad8f350d_224
                                            value_227 = local_t2p_l601_17bd24895f_223
                                            value_228 = value_226 < value_227
                                            value_229 = value_228
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_229:
                                            break
                                        try:
                                            def value_230():
                                                nonlocal local_t2p_l585_ac66cdd81c_17, local_t2p_l587_ef53ba7415_28, local_t2p_l588_bc059e6636_38, local_t2p_l592_8741627745_82, local_t2p_l597_1c17ea01e4_124, local_t2p_l598_9c43c683aa_125, local_t2p_l600_fe6a3b0fe8_164, local_t2p_l601_17bd24895f_223, local_t2p_l602_35ad8f350d_224
                                                with _roots.heap.statement_context:
                                                    value_231 = local_t2p_l596_a29b823e1a_95.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    if value_231 is None:
                                                        raise PortableFault(1, None)
                                                    value_232 = value_231.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = local_t2p_l599_5709d435a3_147.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_235 = local_t2p_l602_35ad8f350d_224
                                                            local_t2p_l603_659002e41b_235 = value_235
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_237 = local_t2p_l603_659002e41b_235
                                                        value_238 = value_237 == 0.0
                                                        if value_238:
                                                            value_239 = "0"
                                                        else:
                                                            value_240 = local_t2p_l603_659002e41b_235
                                                            value_241 = _roots.keep(_t2p_float_text(value_240, 64, "Decimal"))
                                                            value_239 = value_241
                                                        value_242 = _roots.keep(value_239)
                                                    value_243 = value_242 + ""
                                                    value_244 = "" + value_243
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_234, value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = value_232.capacity
                                                    try:
                                                        value_232.cells.append(_Cell(value_246))
                                                        value_248 = len(value_232.cells)
                                                        value_232.capacity = value_247 if value_248 <= value_247 else max(value_248, max(1, value_247 * 2))
                                                        if value_232.capacity != value_247:
                                                            value_232.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_249 = local_t2p_l596_a29b823e1a_95.get()
                                                    _stmt_stack[-1].append(value_249)
                                                    if value_249 is None:
                                                        raise PortableFault(1, None)
                                                    value_250 = value_249.get()
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = len(value_250.cells)
                                                    value_252 = int(value_251) & ((1 << 64) - 1)
                                                    value_253 = float(value_252)
                                                    value_254 = local_t2p_l592_8741627745_82
                                                    value_255 = value_253 == value_254
                                                    if value_255:
                                                        with _roots.heap.statement_context:
                                                            value_256 = local_t2p_l596_a29b823e1a_95.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            _roots.operands[0].append(value_258)
                                                            return (value_258,)
                                                    else:
                                                        pass
                                            _forwarded = value_230()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_259():
                                                nonlocal local_t2p_l585_ac66cdd81c_17, local_t2p_l587_ef53ba7415_28, local_t2p_l588_bc059e6636_38, local_t2p_l592_8741627745_82, local_t2p_l597_1c17ea01e4_124, local_t2p_l598_9c43c683aa_125, local_t2p_l600_fe6a3b0fe8_164, local_t2p_l601_17bd24895f_223, local_t2p_l602_35ad8f350d_224
                                                try:
                                                    value_260 = local_t2p_l602_35ad8f350d_224
                                                    value_261 = value_260 + 1.0
                                                    local_t2p_l602_35ad8f350d_224 = value_261
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_259()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_262 = local_t2p_l597_1c17ea01e4_124
                                local_t2p_l598_9c43c683aa_125 = value_262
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
                value_263 = local_t2p_l596_a29b823e1a_95.get()
                _stmt_stack[-1].append(value_263)
                if value_263 is None:
                    raise PortableFault(1, None)
                value_264 = value_263.get()
                _stmt_stack[-1].append(value_264)
                value_265 = local_t2p_l594_2eb9e74e20_90
                if value_265 is None:
                    raise PortableFault(1, None)
                value_266 = value_265.get()
                _stmt_stack[-1].append(value_266)
                value_267 = local_t2p_l597_1c17ea01e4_124
                value_268 = value_267
                if math.isnan(value_268):
                    value_268 = 0
                elif math.isinf(value_268):
                    value_268 = ((1 << 64) - 1) if value_268 > 0 else 0
                else:
                    value_268 = int(value_268)
                value_269 = int(value_268) & ((1 << 64) - 1)
                value_270 = local_t2p_l594_2eb9e74e20_90
                if value_270 is None:
                    raise PortableFault(1, None)
                value_271 = value_270.get()
                _stmt_stack[-1].append(value_271)
                value_272 = len(value_271.cells)
                value_273 = int(value_272) & ((1 << 64) - 1)
                value_274 = float(value_273)
                value_275 = value_274
                if math.isnan(value_275):
                    value_275 = 0
                elif math.isinf(value_275):
                    value_275 = ((1 << 64) - 1) if value_275 > 0 else 0
                else:
                    value_275 = int(value_275)
                value_276 = int(value_275) & ((1 << 64) - 1)
                if value_269 < 0 or value_276 < value_269 or value_276 > len(value_266.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_277 = _roots.keep(bytearray())
                for value_278 in range(value_269, value_276):
                    value_279 = _roots.keep(value_266.cells[value_278].get())
                    if not (0 <= value_279 <= 65535) or int(value_279) != value_279:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_280 = int(value_279)
                    value_277.append(value_280 & 255)
                    value_277.append(value_280 >> 8)
                try:
                    value_281 = value_277.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_282 = value_281
                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                _stmt_stack[-1].append(value_283)
                value_284 = value_264.capacity
                try:
                    value_264.cells.append(_Cell(value_283))
                    value_285 = len(value_264.cells)
                    value_264.capacity = value_284 if value_285 <= value_284 else max(value_285, max(1, value_284 * 2))
                    if value_264.capacity != value_284:
                        value_264.owner = object()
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
                value_286 = local_t2p_l596_a29b823e1a_95.get()
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_287)
                _stmt_stack[-1].append(value_288)
                _roots.operands[0].append(value_288)
                return value_288
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d = False
def fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d(state, local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d"
    global _linked_fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d = True
    with state._heap.frame(state, (local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l629_84820646ce_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l629_84820646ce_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b(state, value_9)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516(state, value_4, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l630_3cf3c6f06c_12 = value_12
                _roots.scopes[-1].append(local_t2p_l630_3cf3c6f06c_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l628_7e537a3793_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14.tag
                value_16 = value_15 == 7
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l630_3cf3c6f06c_12
                    value_19 = value_18.tag
                    value_20 = value_19 == 7
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l628_7e537a3793_0.get()
                            if value_23.tag != 7:
                                raise PortableFault(1, None)
                            value_24 = value_23._read(0)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_22 = value_25
                        except PortableFault as value_26:
                            value_21 = value_26
                            value_22 = None
                        value_27 = local_t2p_l630_3cf3c6f06c_12
                        if value_27.tag != 7:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                        value_31 = _storage._copy_1ace6f09ebc9cd(value_30, False)
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(5).value = _storage._store_1ace6f09ebc9cd(value_22._cell(5).value, value_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l628_7e537a3793_0.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32.tag != 7:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l630_3cf3c6f06c_12
                        if value_35.tag != 7:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_34, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l628_7e537a3793_0.get()
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l630_3cf3c6f06c_12
                _roots.operands[0].append(value_42)
                return value_42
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

_linked_fn_t2p_rt_regexp_ts_builtinExec_50486___ini_1864df2d97 = False
def fn_t2p_rt_regexp_ts_builtinExec_50486___ini_1864df2d97(state):
    "Generated function: fn_t2p_rt_regexp_ts_builtinExec_50486___ini_1864df2d97"
    global _linked_fn_t2p_rt_regexp_ts_builtinExec_50486___ini_1864df2d97, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_builtinExec_50486___ini_1864df2d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_builtinExec_50486___ini_1864df2d97 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1 = False
def fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_66634____fc3b7e77e8(state)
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
