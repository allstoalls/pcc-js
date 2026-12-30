# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721 = False
def fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, local_t2p_l4413_1c67031bcc_0) -> str:
    "Generated function: fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721"
    global _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721 = True
    with state._heap.frame(state, (local_t2p_l4413_1c67031bcc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4413_1c67031bcc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l4413_1c67031bcc_0.get()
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
                value_9 = local_t2p_l4413_1c67031bcc_0.get()
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                value_13 = _storage._copy_bd2038ed2e069f(value_12, False)
                local_t2p_l4414_effc4e092a_13 = value_13
                _roots.scopes[-1].append(local_t2p_l4414_effc4e092a_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l4414_effc4e092a_13
                value_16 = _storage._read_tag_bd2038ed2e069f(value_15, _roots.operands[-1])
                value_17 = value_16 == 9
                if value_17:
                    try:
                        value_18 = local_t2p_l4414_effc4e092a_13
                        if value_18.tag != 9:
                            raise PortableFault(1, None)
                        value_19 = value_18._read(0)
                        value_20 = value_19 + "() { [native code] }"
                        value_21 = "function " + value_20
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
                value_22 = local_t2p_l4414_effc4e092a_13
                value_23 = _storage._read_tag_bd2038ed2e069f(value_22, _roots.operands[-1])
                value_24 = value_23 == 10
                if value_24:
                    try:
                        value_25 = local_t2p_l4414_effc4e092a_13
                        if value_25.tag != 10:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = value_26 + "() { [native code] }"
                        value_28 = "function " + value_27
                        return value_28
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
                value_29 = local_t2p_l4414_effc4e092a_13
                value_30 = _storage._read_tag_bd2038ed2e069f(value_29, _roots.operands[-1])
                value_31 = value_30 == 12
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l4414_effc4e092a_13
                    value_34 = _storage._read_tag_bd2038ed2e069f(value_33, _roots.operands[-1])
                    value_35 = value_34 == 11
                    value_32 = value_35
                value_36 = value_32
                if not value_32:
                    value_37 = local_t2p_l4414_effc4e092a_13
                    value_38 = _storage._read_tag_bd2038ed2e069f(value_37, _roots.operands[-1])
                    value_39 = value_38 == 4
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l4414_effc4e092a_13
                    value_42 = _storage._read_tag_bd2038ed2e069f(value_41, _roots.operands[-1])
                    value_43 = value_42 == 5
                    value_40 = value_43
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("t2p: Promise diagnostics for source functions/errors need their original diagnostic profile")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44)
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
                value_46 = local_t2p_l4413_1c67031bcc_0.get()
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                local_t2p_l4415_fe6df189ba_47 = _roots.bind(_Cell(value_47))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4416_4cf407ac4a_48 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4417_0c01ee4114_49 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_51 = local_t2p_l4415_fe6df189ba_47.get()
                        value_52 = _storage._read_tag_722c8d56560652(value_51, None)
                        value_53 = value_52 == 7
                        value_54 = value_53
                        if value_53:
                            value_55 = local_t2p_l4417_0c01ee4114_49
                            value_56 = not (value_55)
                            value_54 = value_56
                        value_57 = value_54
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_57:
                        break
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l4418_be0c416105_57 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_59 = local_t2p_l4418_be0c416105_57
                                        value_60 = local_t2p_l4415_fe6df189ba_47.get()
                                        if value_60.tag != 7:
                                            raise PortableFault(1, None)
                                        value_61 = value_60._read(0)
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        value_63 = (value_62._fields[3].get() if value_62._addressed & (1 << 3) else value_62._fields[3])
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        value_65 = len(value_64.cells)
                                        value_66 = int(value_65) & ((1 << 64) - 1)
                                        value_67 = float(value_66)
                                        value_68 = value_59 < value_67
                                        value_69 = value_68
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_69:
                                        break
                                    try:
                                        def value_70():
                                            nonlocal local_t2p_l4416_4cf407ac4a_48, local_t2p_l4417_0c01ee4114_49, local_t2p_l4418_be0c416105_57
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_71 = local_t2p_l4415_fe6df189ba_47.get()
                                                    if value_71.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_72 = value_71._read(0)
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_73 = value_72.get()
                                                    value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    value_76 = local_t2p_l4418_be0c416105_57
                                                    value_77 = value_76
                                                    if math.isnan(value_77):
                                                        value_77 = 0
                                                    elif math.isinf(value_77):
                                                        value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                                    else:
                                                        value_77 = int(value_77)
                                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                                    if value_78 < 0 or value_78 >= len(value_75.cells):
                                                        raise PortableFault(1, None)
                                                    value_79 = value_75.cells[value_78].get()
                                                    local_t2p_l4419_f3883aad9d_79 = value_79
                                                    _roots.scopes[-1].append(local_t2p_l4419_f3883aad9d_79)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_81 = local_t2p_l4419_f3883aad9d_79
                                                    if value_81 is None:
                                                        raise PortableFault(1, None)
                                                    value_82 = value_81.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _storage._copy_722c8d56560652(value_83, False)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = _Cell("toString")
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_85, value_86)
                                                    if value_87:
                                                        try:
                                                            local_t2p_l4417_0c01ee4114_49 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_88 = local_t2p_l4419_f3883aad9d_79
                                                            if value_88 is None:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88.get()
                                                            value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                                                            value_91 = not (value_90)
                                                            value_92 = value_91
                                                            if value_91:
                                                                value_93 = local_t2p_l4419_f3883aad9d_79
                                                                if value_93 is None:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93.get()
                                                                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                                                value_96 = _storage._copy_722c8d56560652(value_95, False)
                                                                value_97 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3.get()
                                                                value_98 = _storage._copy_722c8d56560652(value_97, False)
                                                                value_99 = _storage._equal_722c8d56560652(value_96, value_98)
                                                                value_92 = value_99
                                                            local_t2p_l4416_4cf407ac4a_48 = value_92
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                        value_70()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_100():
                                            nonlocal local_t2p_l4416_4cf407ac4a_48, local_t2p_l4417_0c01ee4114_49, local_t2p_l4418_be0c416105_57
                                            try:
                                                value_101 = local_t2p_l4418_be0c416105_57
                                                value_102 = value_101 + 1.0
                                                local_t2p_l4418_be0c416105_57 = value_102
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_100()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_103 = local_t2p_l4415_fe6df189ba_47.get()
                            _stmt_stack[-1].append(value_103)
                            if value_103.tag != 7:
                                raise PortableFault(1, None)
                            value_104 = value_103._read(0)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_105)
                            _stmt_stack[-1].append(value_106)
                            local_t2p_l4415_fe6df189ba_47.value = _storage._store_722c8d56560652(local_t2p_l4415_fe6df189ba_47.value, value_106)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l4416_4cf407ac4a_48
                value_108 = not (value_107)
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_109 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l4413_1c67031bcc_0.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        with _roots.heap.scope_context:
                            try:
                                value_115 = _Vector([], 0)
                                local_t2p_l4420_22db09b107_115 = _roots.bind(_Cell(value_115))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_117 = _roots.keep(local_t2p_l4420_22db09b107_115)
                            value_118 = value_117
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_111, value_114, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_121)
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
                value_123 = local_t2p_l4414_effc4e092a_13
                value_124 = _storage._read_tag_bd2038ed2e069f(value_123, _roots.operands[-1])
                value_125 = value_124 == 17
                if value_125:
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
                value_126 = local_t2p_l4414_effc4e092a_13
                value_127 = _storage._read_tag_bd2038ed2e069f(value_126, _roots.operands[-1])
                value_128 = value_127 == 18
                if value_128:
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
                value_129 = local_t2p_l4414_effc4e092a_13
                value_130 = _storage._read_tag_bd2038ed2e069f(value_129, _roots.operands[-1])
                value_131 = value_130 == 23
                if value_131:
                    try:
                        return "#<Promise>"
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
                value_132 = local_t2p_l4414_effc4e092a_13
                value_133 = _storage._read_tag_bd2038ed2e069f(value_132, _roots.operands[-1])
                value_134 = value_133 == 0
                if value_134:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_135 = local_t2p_l4413_1c67031bcc_0.get()
                            _stmt_stack[-1].append(value_135)
                            if value_135.tag != 7:
                                raise PortableFault(1, None)
                            value_136 = value_135._read(0)
                            _stmt_stack[-1].append(value_136)
                            if value_136 is None:
                                raise PortableFault(1, None)
                            value_137 = value_136.get()
                            _stmt_stack[-1].append(value_137)
                            value_138 = (value_137._fields[8].get() if value_137._addressed & (1 << 8) else value_137._fields[8])
                            value_139 = value_138 != ""
                            if value_139:
                                try:
                                    value_140 = local_t2p_l4413_1c67031bcc_0.get()
                                    if value_140.tag != 7:
                                        raise PortableFault(1, None)
                                    value_141 = value_140._read(0)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    value_143 = (value_142._fields[8].get() if value_142._addressed & (1 << 8) else value_142._fields[8])
                                    value_144 = value_143 + ">"
                                    value_145 = "#<" + value_144
                                    return value_145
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
                            value_146 = local_t2p_l4413_1c67031bcc_0.get()
                            _stmt_stack[-1].append(value_146)
                            if value_146.tag != 7:
                                raise PortableFault(1, None)
                            value_147 = value_146._read(0)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_148)
                            _stmt_stack[-1].append(value_149)
                            local_t2p_l4421_3ccc38928f_149 = value_149
                            _roots.scopes[-1].append(local_t2p_l4421_3ccc38928f_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_151 = local_t2p_l4421_3ccc38928f_149
                            value_152 = _storage._read_tag_722c8d56560652(value_151, _roots.operands[-1])
                            value_153 = value_152 == 7
                            value_154 = value_153
                            if value_153:
                                value_155 = local_t2p_l4421_3ccc38928f_149
                                if value_155.tag != 7:
                                    raise PortableFault(1, None)
                                value_156 = value_155._read(0)
                                _stmt_stack[-1].append(value_156)
                                value_157 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = _reference_identity(value_156) == _reference_identity(value_157)
                                value_154 = value_158
                            if value_154:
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
                value_159 = _Cell("t2p: Promise executor diagnostics for this object kind/prototype are not translated yet")
                _stmt_stack[-1].append(value_159)
                value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_159)
                _stmt_stack[-1].append(value_160)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9 = False
def fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, local_t2p_l4528_44b22341f4_0, local_t2p_l4529_3eae8945df_1, local_t2p_l4530_f1d904f8d7_2, local_t2p_l4531_c1134cdb40_3):
    "Generated function: fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9"
    global _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9, unit_51fda80c043a, unit_b5e5486ca7f1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9 = True
    with state._heap.frame(state, (local_t2p_l4528_44b22341f4_0, local_t2p_l4529_3eae8945df_1, local_t2p_l4530_f1d904f8d7_2, local_t2p_l4531_c1134cdb40_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l4530_f1d904f8d7_2.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l4530_f1d904f8d7_2.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = value_12 - 1.0
                if value_5 is not None:
                    raise value_5
                value_6._cell(0).value = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4530_f1d904f8d7_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = value_16 != 0.0
                if value_17:
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l4531_c1134cdb40_3.get()
                value_20 = value_19 == 3.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l4528_44b22341f4_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l4529_3eae8945df_1.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _roots.keep(_Vector([value_31], 1))
                                local_t2p_l4532_5180f175c9_32 = _roots.bind(_Cell(value_32))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l4532_5180f175c9_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_27, value_36)
                        _stmt_stack[-1].append(value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l4528_44b22341f4_0.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                        _stmt_stack[-1].append(value_40)
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l4529_3eae8945df_1.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _roots.keep(_Vector([value_48], 1))
                                local_t2p_l4533_9330ac4565_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l4533_9330ac4565_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_42, value_44, value_53)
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_55)
                return value_55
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

_linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864 = False
def fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864(state, local_t2p_l4596_b1683302f7_0, local_t2p_l4597_10519ea4b6_1):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864 = True
    with state._heap.frame(state, (local_t2p_l4596_b1683302f7_0, local_t2p_l4597_10519ea4b6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4596_b1683302f7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l4597_10519ea4b6_1.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l4598_3e2bef91c6_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l4598_3e2bef91c6_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, value_5, value_13)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1(state, local_t2p_l4627_0d9729eec9_0, local_t2p_l4628_7964f47b48_1, local_t2p_l4629_e2fdf7b3a4_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1, unit_912eeadc70ed
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1 = True
    with state._heap.frame(state, (local_t2p_l4627_0d9729eec9_0, local_t2p_l4628_7964f47b48_1, local_t2p_l4629_e2fdf7b3a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4627_0d9729eec9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4629_e2fdf7b3a4_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4628_7964f47b48_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, value_5, value_8, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
