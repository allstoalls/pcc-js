# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_charClass_20408____c16531b343 = False
def fn_t2p_rt_regexp_ts_charClass_20408____c16531b343(state, local_t2p_l7436_c0c084a89a_0):
    "Generated function: fn_t2p_rt_regexp_ts_charClass_20408____c16531b343"
    global _linked_fn_t2p_rt_regexp_ts_charClass_20408____c16531b343, unit_881de94e997a, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_charClass_20408____c16531b343:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_charClass_20408____c16531b343 = True
    with state._heap.frame(state, (local_t2p_l7436_c0c084a89a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l7436_c0c084a89a_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l7436_c0c084a89a_0.get()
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
                value_11 = local_t2p_l7436_c0c084a89a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(94.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_12, value_13)
                local_t2p_l7437_53a91c2140_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_16 = _Vector([], 0)
                        local_t2p_l7438_962a315365_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l7438_962a315365_16)
                    value_19 = value_18
                local_t2p_l7439_717dee6ee4_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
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
                            value_21 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_22 = local_t2p_l7436_c0c084a89a_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_23)
                                    value_25 = value_24 < 0.0
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l7437_53a91c2140_14
                                            _stmt_stack.append([])
                                            try:
                                                value_27 = local_t2p_l7436_c0c084a89a_0.get()
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell(value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = _Cell("Unterminated character class")
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_28, value_29)
                                                _stmt_stack[-1].append(value_30)
                                                _roots.operands[0].append(value_30)
                                                return (value_30,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_26()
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
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l7436_c0c084a89a_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(93.0)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_32, value_33)
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l7437_53a91c2140_14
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
                                        value_35()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_36 = _Vector([], 0)
                                            local_t2p_l7440_12424e91b4_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_38 = _roots.keep(local_t2p_l7440_12424e91b4_36)
                                        value_39 = value_38
                                    local_t2p_l7441_cca4d57103_39 = _roots.bind(_Cell(value_39))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l7436_c0c084a89a_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l7441_cca4d57103_39.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_classAtom_19921____0f53ce8a83(state, value_42, value_44)
                                    local_t2p_l7442_fcea71593c_45 = value_45
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l7436_c0c084a89a_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_48)
                                    value_50 = value_49 == 45.0
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l7436_c0c084a89a_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_53, value_54)
                                        value_56 = value_55 != 93.0
                                        value_51 = value_56
                                    value_57 = value_51
                                    if value_51:
                                        value_58 = local_t2p_l7436_c0c084a89a_0.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_59, value_60)
                                        value_62 = value_61 >= 0.0
                                        value_57 = value_62
                                    if value_57:
                                        def value_63():
                                            nonlocal local_t2p_l7437_53a91c2140_14, local_t2p_l7442_fcea71593c_45
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_64 = None
                                                    try:
                                                        value_66 = local_t2p_l7436_c0c084a89a_0.get()
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        value_65 = value_67
                                                    except PortableFault as value_68:
                                                        value_64 = value_68
                                                        value_65 = None
                                                    value_69 = local_t2p_l7436_c0c084a89a_0.get()
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                                    value_72 = value_71 + 1.0
                                                    if value_64 is not None:
                                                        raise value_64
                                                    value_65._cell(1).value = value_72
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_73 = _Vector([], 0)
                                                            local_t2p_l7443_1050349fa0_73 = _roots.bind(_Cell(value_73))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_75 = _roots.keep(local_t2p_l7443_1050349fa0_73)
                                                        value_76 = value_75
                                                    local_t2p_l7444_d91370baf8_76 = value_76
                                                    _roots.scopes[-1].append(local_t2p_l7444_d91370baf8_76)
                                                _stmt_stack.append([])
                                                try:
                                                    value_78 = local_t2p_l7436_c0c084a89a_0.get()
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = local_t2p_l7444_d91370baf8_76
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_classAtom_19921____0f53ce8a83(state, value_79, value_81)
                                                    local_t2p_l7445_613bd1c8c8_82 = value_82
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_84 = local_t2p_l7442_fcea71593c_45
                                                    value_85 = value_84
                                                    if value_84:
                                                        value_86 = local_t2p_l7445_613bd1c8c8_82
                                                        value_85 = value_86
                                                    if value_85:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l7441_cca4d57103_39.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = 0.0
                                                            if math.isnan(value_89):
                                                                value_89 = 0
                                                            elif math.isinf(value_89):
                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                            else:
                                                                value_89 = int(value_89)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            if value_90 < 0 or value_90 >= len(value_88.cells):
                                                                raise PortableFault(1, None)
                                                            value_91 = value_88.cells[value_90].get()
                                                            value_92 = local_t2p_l7444_d91370baf8_76
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = 0.0
                                                            if math.isnan(value_94):
                                                                value_94 = 0
                                                            elif math.isinf(value_94):
                                                                value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                            else:
                                                                value_94 = int(value_94)
                                                            value_95 = int(value_94) & ((1 << 64) - 1)
                                                            if value_95 < 0 or value_95 >= len(value_93.cells):
                                                                raise PortableFault(1, None)
                                                            value_96 = value_93.cells[value_95].get()
                                                            value_97 = value_91 > value_96
                                                            if value_97:
                                                                with _roots.heap.statement_context:
                                                                    value_98 = local_t2p_l7436_c0c084a89a_0.get()
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = _Cell("Range out of order in character class")
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_99, value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    _roots.operands[0].append(value_101)
                                                                    return (value_101,)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l7439_717dee6ee4_19.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = local_t2p_l7441_cca4d57103_39.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            if value_104 is None:
                                                                raise PortableFault(1, None)
                                                            value_105 = value_104.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = 0.0
                                                            if math.isnan(value_106):
                                                                value_106 = 0
                                                            elif math.isinf(value_106):
                                                                value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                                            else:
                                                                value_106 = int(value_106)
                                                            value_107 = int(value_106) & ((1 << 64) - 1)
                                                            if value_107 < 0 or value_107 >= len(value_105.cells):
                                                                raise PortableFault(1, None)
                                                            value_108 = value_105.cells[value_107].get()
                                                            value_109 = value_103.capacity
                                                            try:
                                                                value_103.cells.append(_Cell(value_108))
                                                                value_110 = len(value_103.cells)
                                                                value_103.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                                                if value_103.capacity != value_109:
                                                                    value_103.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_111 = local_t2p_l7439_717dee6ee4_19.get()
                                                            _stmt_stack[-1].append(value_111)
                                                            if value_111 is None:
                                                                raise PortableFault(1, None)
                                                            value_112 = value_111.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = local_t2p_l7444_d91370baf8_76
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_114 = value_113.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = 0.0
                                                            if math.isnan(value_115):
                                                                value_115 = 0
                                                            elif math.isinf(value_115):
                                                                value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                                            else:
                                                                value_115 = int(value_115)
                                                            value_116 = int(value_115) & ((1 << 64) - 1)
                                                            if value_116 < 0 or value_116 >= len(value_114.cells):
                                                                raise PortableFault(1, None)
                                                            value_117 = value_114.cells[value_116].get()
                                                            value_118 = value_112.capacity
                                                            try:
                                                                value_112.cells.append(_Cell(value_117))
                                                                value_119 = len(value_112.cells)
                                                                value_112.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                                                                if value_112.capacity != value_118:
                                                                    value_112.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_120 = local_t2p_l7436_c0c084a89a_0.get()
                                                            _stmt_stack[-1].append(value_120)
                                                            if value_120 is None:
                                                                raise PortableFault(1, None)
                                                            value_121 = value_120.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                                                            if value_122:
                                                                with _roots.heap.statement_context:
                                                                    value_123 = local_t2p_l7436_c0c084a89a_0.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _Cell(value_123)
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = _Cell("Invalid character class")
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_124, value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    _roots.operands[0].append(value_126)
                                                                    return (value_126,)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_127 = local_t2p_l7439_717dee6ee4_19.get()
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = _Cell(value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = local_t2p_l7441_cca4d57103_39.get()
                                                                    _stmt_stack[-1].append(value_129)
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_128, value_130)
                                                                with _roots.heap.statement_context:
                                                                    value_132 = local_t2p_l7439_717dee6ee4_19.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    if value_132 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_133 = value_132.get()
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = value_133.capacity
                                                                    try:
                                                                        value_133.cells.append(_Cell(45.0))
                                                                        value_135 = len(value_133.cells)
                                                                        value_133.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                                                        if value_133.capacity != value_134:
                                                                            value_133.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_136 = local_t2p_l7439_717dee6ee4_19.get()
                                                                    _stmt_stack[-1].append(value_136)
                                                                    if value_136 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_137 = value_136.get()
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = value_137.capacity
                                                                    try:
                                                                        value_137.cells.append(_Cell(45.0))
                                                                        value_139 = len(value_137.cells)
                                                                        value_137.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                                                                        if value_137.capacity != value_138:
                                                                            value_137.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_140 = local_t2p_l7439_717dee6ee4_19.get()
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = _Cell(value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = local_t2p_l7444_d91370baf8_76
                                                                    value_143 = _Cell(value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_141, value_143)
                                        _forwarded = value_63()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_145():
                                            nonlocal local_t2p_l7437_53a91c2140_14, local_t2p_l7442_fcea71593c_45
                                            _stmt_stack.append([])
                                            try:
                                                value_146 = local_t2p_l7439_717dee6ee4_19.get()
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = _Cell(value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = local_t2p_l7441_cca4d57103_39.get()
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell(value_148)
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_147, value_149)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_145()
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
                value_151 = local_t2p_l7436_c0c084a89a_0.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l7439_717dee6ee4_19.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_normalize_21441____d44b158e56(state, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l7437_53a91c2140_14
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_881de94e997a.fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244(state, value_152, value_156, value_158)
                _stmt_stack[-1].append(value_159)
                _roots.operands[0].append(value_159)
                return value_159
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_regexp_ts_isLineTerminator_24214__3b139c1a0f(state, local_t2p_l7483_f76a4353f2_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isLineTerminator_24214__3b139c1a0f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l7483_f76a4353f2_0.get()
            value_3 = value_2 == 10.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l7483_f76a4353f2_0.get()
                value_6 = value_5 == 13.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l7483_f76a4353f2_0.get()
                value_9 = value_8 == 8232.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l7483_f76a4353f2_0.get()
                value_12 = value_11 == 8233.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7483_f76a4353f2_0, _leaf_result))

def fn_t2p_rt_regexp_ts_isWordChar_24331____e49418d400(state, local_t2p_l7484_6262309dc8_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isWordChar_24331____e49418d400"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l7484_6262309dc8_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l7484_6262309dc8_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l7484_6262309dc8_0.get()
                value_9 = value_8 >= 65.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l7484_6262309dc8_0.get()
                    value_12 = value_11 <= 90.0
                    value_10 = value_12
                value_7 = value_10
            value_13 = value_7
            if not value_7:
                value_14 = local_t2p_l7484_6262309dc8_0.get()
                value_15 = value_14 == 95.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l7484_6262309dc8_0.get()
                value_18 = value_17 >= 97.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l7484_6262309dc8_0.get()
                    value_21 = value_20 <= 122.0
                    value_19 = value_21
                value_16 = value_19
            _leaf_result = value_16
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7484_6262309dc8_0, _leaf_result))

def fn_t2p_rt_regexp_ts_canonicalFlags_36284____c58919097c(state, local_t2p_l7603_11d80dcc8f_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_canonicalFlags_36284____c58919097c"
    with state._heap.frame(state, (local_t2p_l7603_11d80dcc8f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l7604_33df797eac_1 = "dgimsuvy"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l7603_11d80dcc8f_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l7605_2fa8d1591f_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l7605_2fa8d1591f_6)
                    value_9 = value_8
                local_t2p_l7606_3b423d3c4a_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l7604_33df797eac_1
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l7607_5d46e960e2_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l7607_5d46e960e2_14)
                    value_17 = value_16
                local_t2p_l7608_3c5d8714bc_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7609_5787b92636_18 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7610_3f0e55ba1a_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l7610_3f0e55ba1a_19
                            value_22 = local_t2p_l7608_3c5d8714bc_17.get()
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
                                    local_t2p_l7611_abd3e85147_28 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l7611_abd3e85147_28
                                            value_31 = local_t2p_l7606_3b423d3c4a_9.get()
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
                                                nonlocal local_t2p_l7604_33df797eac_1, local_t2p_l7609_5787b92636_18, local_t2p_l7610_3f0e55ba1a_19, local_t2p_l7611_abd3e85147_28
                                                with _roots.heap.statement_context:
                                                    value_39 = local_t2p_l7606_3b423d3c4a_9.get()
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l7611_abd3e85147_28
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
                                                    value_45 = local_t2p_l7608_3c5d8714bc_17.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = local_t2p_l7610_3f0e55ba1a_19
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
                                                            value_52 = local_t2p_l7609_5787b92636_18
                                                            value_53 = local_t2p_l7608_3c5d8714bc_17.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            if value_53 is None:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53.get()
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = local_t2p_l7610_3f0e55ba1a_19
                                                            value_56 = value_55
                                                            if math.isnan(value_56):
                                                                value_56 = 0
                                                            elif math.isinf(value_56):
                                                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                                            else:
                                                                value_56 = int(value_56)
                                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                                            value_58 = local_t2p_l7610_3f0e55ba1a_19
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
                                                            local_t2p_l7609_5787b92636_18 = value_67
                                                    else:
                                                        pass
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_68():
                                                nonlocal local_t2p_l7604_33df797eac_1, local_t2p_l7609_5787b92636_18, local_t2p_l7610_3f0e55ba1a_19, local_t2p_l7611_abd3e85147_28
                                                try:
                                                    value_69 = local_t2p_l7611_abd3e85147_28
                                                    value_70 = value_69 + 1.0
                                                    local_t2p_l7611_abd3e85147_28 = value_70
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
                                value_71 = local_t2p_l7610_3f0e55ba1a_19
                                value_72 = value_71 + 1.0
                                local_t2p_l7610_3f0e55ba1a_19 = value_72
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
                value_73 = local_t2p_l7609_5787b92636_18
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2 = False
def fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2(state):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2, unit_4f482208d373, unit_5a6dc32cde16, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_ea7d341df42a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("RegExp")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2, invoke, clone, state._function_code(unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l7809_c2eb29f1b1_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l7809_c2eb29f1b1_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l7809_c2eb29f1b1_12
                            value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                            value_16 = value_15 == 6
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l7809_c2eb29f1b1_12
                                    if value_17.tag != 6:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = value_21
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_22,))
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_19, value_20, value_24, value_25, value_26, value_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l7809_c2eb29f1b1_12
                                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(False)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_30, value_31, value_34, value_35, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_39 = local_t2p_l7809_c2eb29f1b1_12
                            value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                            value_41 = value_40 == 6
                            if value_41:
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l7809_c2eb29f1b1_12
                                    if value_42.tag != 6:
                                        raise PortableFault(1, None)
                                    value_43 = value_42._read(0)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("RegExp")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_44, value_45)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_47 = local_t2p_l7809_c2eb29f1b1_12
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4.value, value_48)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l7809_c2eb29f1b1_12
                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4(state, value_51)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_53 = state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4.get()
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226 = False
def fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("sticky")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get sticky")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("y")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab = False
def fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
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
                value_7 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a = False
def fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a(state):
    "Generated function: fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a"
    global _linked_fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9 = False
def fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc = False
def fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_compiledFlags_1955___in_91183f6fa3(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_57193_done___in_5a90c81256(state)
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
