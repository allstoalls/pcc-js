# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe = False
def fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe(state, local_t2p_l3136_f0667162d2_0) -> str:
    "Generated function: fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe"
    global _linked_fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe, unit_73e301235121, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe = True
    with state._heap.frame(state, (local_t2p_l3136_f0667162d2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3136_f0667162d2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3136_f0667162d2_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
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
                value_9 = local_t2p_l3136_f0667162d2_0.get()
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _storage._copy_798546d244897c(value_12, False)
                local_t2p_l3137_373920fb86_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3137_373920fb86_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3137_373920fb86_13
                value_17 = _storage._read_tag_798546d244897c(value_15, _stmt_stack[-1])
                value_18 = value_17 == 9
                if value_18:
                    try:
                        value_19 = local_t2p_l3137_373920fb86_13
                        if value_19.tag != 9:
                            raise PortableFault(1, None)
                        value_20 = value_19.cells[0].get()
                        value_21 = "function " + value_20
                        value_22 = value_21 + "() { [native code] }"
                        return value_22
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
                value_23 = local_t2p_l3137_373920fb86_13
                value_25 = _storage._read_tag_798546d244897c(value_23, _stmt_stack[-1])
                value_26 = value_25 == 10
                if value_26:
                    try:
                        value_27 = local_t2p_l3137_373920fb86_13
                        if value_27.tag != 10:
                            raise PortableFault(1, None)
                        value_28 = value_27.cells[0].get()
                        value_29 = "function " + value_28
                        value_30 = value_29 + "() { [native code] }"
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
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l3137_373920fb86_13
                value_33 = _storage._read_tag_798546d244897c(value_31, _stmt_stack[-1])
                value_34 = value_33 == 12
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l3137_373920fb86_13
                    value_38 = _storage._read_tag_798546d244897c(value_36, _stmt_stack[-1])
                    value_39 = value_38 == 11
                    value_35 = value_39
                value_40 = value_35
                if not value_35:
                    value_41 = local_t2p_l3137_373920fb86_13
                    value_43 = _storage._read_tag_798546d244897c(value_41, _stmt_stack[-1])
                    value_44 = value_43 == 4
                    value_40 = value_44
                value_45 = value_40
                if not value_40:
                    value_46 = local_t2p_l3137_373920fb86_13
                    value_48 = _storage._read_tag_798546d244897c(value_46, _stmt_stack[-1])
                    value_49 = value_48 == 5
                    value_45 = value_49
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_50 = _Cell("t2p: Promise diagnostics for source functions/errors need their original diagnostic profile")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_50)
                        _stmt_stack[-1].append(value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l3136_f0667162d2_0.get()
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                local_t2p_l3138_40c572acc3_53 = _roots.bind(_Cell(value_53))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3139_1c128a7f5b_54 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3140_e1b1d42ad3_55 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_57 = local_t2p_l3138_40c572acc3_53.get()
                        value_58 = _storage._read_tag_37f69ecb266d05(value_57, None)
                        value_59 = value_58 == 6
                        value_60 = value_59
                        if value_59:
                            value_61 = local_t2p_l3140_e1b1d42ad3_55
                            value_62 = not (value_61)
                            value_60 = value_62
                        value_63 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_63:
                        break
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3141_d6bdd36336_63 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_65 = local_t2p_l3141_d6bdd36336_63
                                        value_66 = local_t2p_l3138_40c572acc3_53.get()
                                        if value_66.tag != 6:
                                            raise PortableFault(1, None)
                                        value_67 = value_66._read(0)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                                        if value_69 is None:
                                            raise PortableFault(1, None)
                                        value_70 = value_69.get()
                                        value_71 = len(value_70.cells)
                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                        value_73 = float(value_72)
                                        value_74 = value_65 < value_73
                                        value_75 = value_74
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_75:
                                        break
                                    try:
                                        def value_76():
                                            nonlocal local_t2p_l3139_1c128a7f5b_54, local_t2p_l3140_e1b1d42ad3_55, local_t2p_l3141_d6bdd36336_63
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_77 = local_t2p_l3138_40c572acc3_53.get()
                                                    if value_77.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_78 = value_77._read(0)
                                                    if value_78 is None:
                                                        raise PortableFault(1, None)
                                                    value_79 = value_78.get()
                                                    value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.get()
                                                    value_82 = local_t2p_l3141_d6bdd36336_63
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
                                                    local_t2p_l3142_26e6b42e41_85 = value_85
                                                    _roots.scopes[-1].append(local_t2p_l3142_26e6b42e41_85)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_87 = local_t2p_l3142_26e6b42e41_85
                                                    if value_87 is None:
                                                        raise PortableFault(1, None)
                                                    value_88 = value_87.get()
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = _Cell(value_90)
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _Cell("toString")
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_91, value_92)
                                                    if value_93:
                                                        try:
                                                            local_t2p_l3140_e1b1d42ad3_55 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_94 = local_t2p_l3142_26e6b42e41_85
                                                            if value_94 is None:
                                                                raise PortableFault(1, None)
                                                            value_95 = value_94.get()
                                                            value_96 = (value_95._fields[4].get() if value_95._addressed & (1 << 4) else value_95._fields[4])
                                                            value_97 = not (value_96)
                                                            value_98 = value_97
                                                            if value_97:
                                                                value_99 = local_t2p_l3142_26e6b42e41_85
                                                                if value_99 is None:
                                                                    raise PortableFault(1, None)
                                                                value_100 = value_99.get()
                                                                value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                                                                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                                                value_103 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677.get()
                                                                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                                                value_105 = _storage._equal_37f69ecb266d05(value_102, value_104)
                                                                value_98 = value_105
                                                            local_t2p_l3139_1c128a7f5b_54 = value_98
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                        value_76()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_106():
                                            nonlocal local_t2p_l3139_1c128a7f5b_54, local_t2p_l3140_e1b1d42ad3_55, local_t2p_l3141_d6bdd36336_63
                                            try:
                                                value_107 = local_t2p_l3141_d6bdd36336_63
                                                value_108 = value_107 + 1.0
                                                local_t2p_l3141_d6bdd36336_63 = value_108
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_106()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l3138_40c572acc3_53.get()
                            _stmt_stack[-1].append(value_109)
                            if value_109.tag != 6:
                                raise PortableFault(1, None)
                            value_110 = value_109._read(0)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_111)
                            _stmt_stack[-1].append(value_112)
                            local_t2p_l3138_40c572acc3_53.value = _storage._store_37f69ecb266d05(local_t2p_l3138_40c572acc3_53.value, value_112)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l3139_1c128a7f5b_54
                value_114 = not (value_113)
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l3136_f0667162d2_0.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = _Vector([], 0)
                                local_t2p_l3143_0c6658a7c8_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l3143_0c6658a7c8_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_117, value_120, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_127)
                        return value_128
                    except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l3137_373920fb86_13
                value_131 = _storage._read_tag_798546d244897c(value_129, _stmt_stack[-1])
                value_132 = value_131 == 17
                if value_132:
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
                value_133 = local_t2p_l3137_373920fb86_13
                value_135 = _storage._read_tag_798546d244897c(value_133, _stmt_stack[-1])
                value_136 = value_135 == 18
                if value_136:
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
                value_137 = local_t2p_l3137_373920fb86_13
                value_139 = _storage._read_tag_798546d244897c(value_137, _stmt_stack[-1])
                value_140 = value_139 == 23
                if value_140:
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
                value_141 = local_t2p_l3137_373920fb86_13
                value_143 = _storage._read_tag_798546d244897c(value_141, _stmt_stack[-1])
                value_144 = value_143 == 0
                if value_144:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_145 = local_t2p_l3136_f0667162d2_0.get()
                            _stmt_stack[-1].append(value_145)
                            if value_145.tag != 6:
                                raise PortableFault(1, None)
                            value_146 = value_145._read(0)
                            _stmt_stack[-1].append(value_146)
                            if value_146 is None:
                                raise PortableFault(1, None)
                            value_147 = value_146.get()
                            _stmt_stack[-1].append(value_147)
                            value_148 = (value_147._fields[7].get() if value_147._addressed & (1 << 7) else value_147._fields[7])
                            value_149 = value_148 != ""
                            if value_149:
                                try:
                                    value_150 = local_t2p_l3136_f0667162d2_0.get()
                                    if value_150.tag != 6:
                                        raise PortableFault(1, None)
                                    value_151 = value_150._read(0)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    value_153 = (value_152._fields[7].get() if value_152._addressed & (1 << 7) else value_152._fields[7])
                                    value_154 = "#<" + value_153
                                    value_155 = value_154 + ">"
                                    return value_155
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
                            value_156 = local_t2p_l3136_f0667162d2_0.get()
                            _stmt_stack[-1].append(value_156)
                            if value_156.tag != 6:
                                raise PortableFault(1, None)
                            value_157 = value_156._read(0)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            local_t2p_l3144_61af49c519_159 = value_159
                            _roots.scopes[-1].append(local_t2p_l3144_61af49c519_159)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_161 = local_t2p_l3144_61af49c519_159
                            value_162 = _storage._read_tag_37f69ecb266d05(value_161, _roots.operands[-1])
                            value_163 = value_162 == 6
                            value_164 = value_163
                            if value_163:
                                value_165 = local_t2p_l3144_61af49c519_159
                                if value_165.tag != 6:
                                    raise PortableFault(1, None)
                                value_166 = value_165._read(0)
                                _stmt_stack[-1].append(value_166)
                                value_167 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                _stmt_stack[-1].append(value_167)
                                value_168 = _reference_identity(value_166) == _reference_identity(value_167)
                                value_164 = value_168
                            if value_164:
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
                value_169 = _Cell("t2p: Promise executor diagnostics for this object kind/prototype are not translated yet")
                _stmt_stack[-1].append(value_169)
                value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_169)
                _stmt_stack[-1].append(value_170)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a = False
def fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a(state, local_t2p_l3331_e95f03ea3f_0, local_t2p_l3332_52e6bf1c59_1, local_t2p_l3333_71fb1aca8e_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a, unit_85e7203d7b78
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a = True
    with state._heap.frame(state, (local_t2p_l3331_e95f03ea3f_0, local_t2p_l3332_52e6bf1c59_1, local_t2p_l3333_71fb1aca8e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3331_e95f03ea3f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3333_71fb1aca8e_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3332_52e6bf1c59_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_85e7203d7b78.fn_t2p_rt_promise_ts_reaction_9070____01781886ff(state, value_5, value_8, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
