# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5 = False
def fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, local_t2p_l7283_af4ad8eb8f_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5"
    global _linked_fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5 = True
    with state._heap.frame(state, (local_t2p_l7283_af4ad8eb8f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7283_af4ad8eb8f_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l7283_af4ad8eb8f_0.get()
                    value_7 = value_6 >= 97.0
                    value_8 = value_7
                    if value_7:
                        value_9 = local_t2p_l7283_af4ad8eb8f_0.get()
                        value_10 = value_9 <= 102.0
                        value_8 = value_10
                    value_5 = value_8
                value_11 = value_5
                if not value_5:
                    value_12 = local_t2p_l7283_af4ad8eb8f_0.get()
                    value_13 = value_12 >= 65.0
                    value_14 = value_13
                    if value_13:
                        value_15 = local_t2p_l7283_af4ad8eb8f_0.get()
                        value_16 = value_15 <= 70.0
                        value_14 = value_16
                    value_11 = value_14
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

_linked_fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6 = False
def fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6(state, local_t2p_l7387_90c679ac0b_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6"
    global _linked_fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6, unit_8464c6923070, unit_9770eb13ba5c, unit_e6652cdee45c, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6 = True
    with state._heap.frame(state, (local_t2p_l7387_90c679ac0b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(123.0)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_7, value_8)
                    value_5 = value_9
                if value_5:
                    try:
                        local_t2p_l7388_07310058c6_9 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = local_t2p_l7387_90c679ac0b_0.get()
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                        local_t2p_l7389_750e2f8904_13 = value_13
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
                                value_15 = local_t2p_l7387_90c679ac0b_0.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_16)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_18)
                                value_20 = value_19
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_20:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l7388_07310058c6_9
                                    value_22 = value_21 * 16.0
                                    value_23 = local_t2p_l7387_90c679ac0b_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_24)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_26)
                                    value_28 = value_22 + value_27
                                    local_t2p_l7388_07310058c6_9 = value_28
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_29 = None
                                    try:
                                        value_31 = local_t2p_l7387_90c679ac0b_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_30 = value_32
                                    except PortableFault as value_33:
                                        value_29 = value_33
                                        value_30 = None
                                    value_34 = local_t2p_l7387_90c679ac0b_0.get()
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                    value_37 = value_36 + 1.0
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(1).value = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l7388_07310058c6_9
                                    value_39 = value_38 > 1114111.0
                                    if value_39:
                                        def value_40():
                                            nonlocal local_t2p_l7388_07310058c6_9, local_t2p_l7389_750e2f8904_13
                                            with _roots.heap.statement_context:
                                                value_41 = local_t2p_l7387_90c679ac0b_0.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell("Invalid Unicode escape")
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_42, value_43)
                                                _stmt_stack[-1].append(value_44)
                                            with _roots.heap.statement_context:
                                                return (0.0,)
                                        _forwarded = value_40()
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
                        value_45 = local_t2p_l7387_90c679ac0b_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                        value_48 = local_t2p_l7389_750e2f8904_13
                        value_49 = value_47 == value_48
                        value_50 = value_49
                        if not value_49:
                            value_51 = local_t2p_l7387_90c679ac0b_0.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(125.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_52, value_53)
                            value_55 = not (value_54)
                            value_50 = value_55
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l7387_90c679ac0b_0.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("Invalid Unicode escape")
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_60 = local_t2p_l7388_07310058c6_9
                        return value_60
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
                value_61 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_62)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_64)
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(1.0)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_68, value_69)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_71)
                    value_66 = value_72
                value_73 = value_66
                if value_66:
                    value_74 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(2.0)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_75, value_76)
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_78)
                    value_73 = value_79
                value_80 = value_73
                if value_73:
                    value_81 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(3.0)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_82, value_83)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_85)
                    value_80 = value_86
                value_87 = not (value_80)
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l7387_90c679ac0b_0.get()
                        _stmt_stack[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                        if value_90:
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l7387_90c679ac0b_0.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell("Invalid Unicode escape")
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_92, value_93)
                                _stmt_stack[-1].append(value_94)
                            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        return 117.0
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
                value_95 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_96)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_98)
                value_100 = value_99 * 4096.0
                value_101 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(1.0)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_102, value_103)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_105)
                value_107 = value_106 * 256.0
                value_108 = value_100 + value_107
                value_109 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(2.0)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_110, value_111)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_113)
                value_115 = value_114 * 16.0
                value_116 = value_108 + value_115
                value_117 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(3.0)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_118, value_119)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_121)
                value_123 = value_116 + value_122
                local_t2p_l7390_22ee1b2242_123 = value_123
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = None
                try:
                    value_127 = local_t2p_l7387_90c679ac0b_0.get()
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127.get()
                    value_126 = value_128
                except PortableFault as value_129:
                    value_125 = value_129
                    value_126 = None
                value_130 = local_t2p_l7387_90c679ac0b_0.get()
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130.get()
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                value_133 = value_132 + 4.0
                if value_125 is not None:
                    raise value_125
                value_126._cell(1).value = value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l7387_90c679ac0b_0.get()
                _stmt_stack[-1].append(value_134)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _stmt_stack[-1].append(value_135)
                value_136 = (value_135._fields[2].get() if value_135._addressed & (1 << 2) else value_135._fields[2])
                value_137 = value_136
                if value_136:
                    value_138 = local_t2p_l7390_22ee1b2242_123
                    value_139 = value_138 >= 55296.0
                    value_137 = value_139
                value_140 = value_137
                if value_137:
                    value_141 = local_t2p_l7390_22ee1b2242_123
                    value_142 = value_141 <= 56319.0
                    value_140 = value_142
                value_143 = value_140
                if value_140:
                    value_144 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_144)
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_145)
                    value_147 = value_146 == 92.0
                    value_143 = value_147
                value_148 = value_143
                if value_143:
                    value_149 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_149)
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = _Cell(1.0)
                    _stmt_stack[-1].append(value_151)
                    value_152 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_150, value_151)
                    value_153 = value_152 == 117.0
                    value_148 = value_153
                value_154 = value_148
                if value_148:
                    value_155 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_155)
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = _Cell(2.0)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_156, value_157)
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_159)
                    value_154 = value_160
                value_161 = value_154
                if value_154:
                    value_162 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell(3.0)
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_163, value_164)
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_166)
                    value_161 = value_167
                value_168 = value_161
                if value_161:
                    value_169 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_169)
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = _Cell(4.0)
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_170, value_171)
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_173)
                    value_168 = value_174
                value_175 = value_168
                if value_168:
                    value_176 = local_t2p_l7387_90c679ac0b_0.get()
                    _stmt_stack[-1].append(value_176)
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = _Cell(5.0)
                    _stmt_stack[-1].append(value_178)
                    value_179 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_177, value_178)
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_180)
                    value_175 = value_181
                if value_175:
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l7387_90c679ac0b_0.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(2.0)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_183, value_184)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_186)
                        value_188 = value_187 * 4096.0
                        value_189 = local_t2p_l7387_90c679ac0b_0.get()
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(3.0)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_190, value_191)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_193)
                        value_195 = value_194 * 256.0
                        value_196 = value_188 + value_195
                        value_197 = local_t2p_l7387_90c679ac0b_0.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(4.0)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_198, value_199)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_201)
                        value_203 = value_202 * 16.0
                        value_204 = value_196 + value_203
                        value_205 = local_t2p_l7387_90c679ac0b_0.get()
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(5.0)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_206, value_207)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_209)
                        value_211 = value_204 + value_210
                        local_t2p_l7391_3eafd1e695_211 = value_211
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l7391_3eafd1e695_211
                        value_214 = value_213 >= 56320.0
                        value_215 = value_214
                        if value_214:
                            value_216 = local_t2p_l7391_3eafd1e695_211
                            value_217 = value_216 <= 57343.0
                            value_215 = value_217
                        if value_215:
                            try:
                                value_218 = None
                                try:
                                    value_220 = local_t2p_l7387_90c679ac0b_0.get()
                                    if value_220 is None:
                                        raise PortableFault(1, None)
                                    value_221 = value_220.get()
                                    value_219 = value_221
                                except PortableFault as value_222:
                                    value_218 = value_222
                                    value_219 = None
                                value_223 = local_t2p_l7387_90c679ac0b_0.get()
                                if value_223 is None:
                                    raise PortableFault(1, None)
                                value_224 = value_223.get()
                                value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                                value_226 = value_225 + 6.0
                                if value_218 is not None:
                                    raise value_218
                                value_219._cell(1).value = value_226
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_227 = local_t2p_l7390_22ee1b2242_123
                                value_228 = value_227 - 55296.0
                                value_229 = value_228 * 1024.0
                                value_230 = local_t2p_l7391_3eafd1e695_211
                                value_231 = value_230 - 56320.0
                                value_232 = value_229 + value_231
                                value_233 = value_232 + 65536.0
                                return value_233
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
                value_234 = local_t2p_l7390_22ee1b2242_123
                return value_234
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

def fn_t2p_rt_regexp_ts_normalize_21441____d44b158e56(state, local_t2p_l7446_e7369aab17_0):
    "Generated function: fn_t2p_rt_regexp_ts_normalize_21441____d44b158e56"
    with state._heap.frame(state, (local_t2p_l7446_e7369aab17_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l7447_2715c73919_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7447_2715c73919_2)
                    value_5 = value_4
                local_t2p_l7448_557152ab7f_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = _Vector([], 0)
                        local_t2p_l7449_7755ebefec_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l7449_7755ebefec_7)
                    value_10 = value_9
                local_t2p_l7450_d42bf9bcdd_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7451_91bf4d0743_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l7451_91bf4d0743_11
                            value_14 = local_t2p_l7446_e7369aab17_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            try:
                                value_21 = local_t2p_l7448_557152ab7f_5.get()
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                value_23 = len(value_22.cells)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                value_25 = float(value_24)
                                local_t2p_l7452_663e6689e6_25 = value_25
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_27 = local_t2p_l7452_663e6689e6_25
                                        value_28 = value_27 > 0.0
                                        value_29 = value_28
                                        if value_28:
                                            value_30 = local_t2p_l7448_557152ab7f_5.get()
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            value_32 = local_t2p_l7452_663e6689e6_25
                                            value_33 = value_32 - 1.0
                                            value_34 = value_33
                                            if math.isnan(value_34):
                                                value_34 = 0
                                            elif math.isinf(value_34):
                                                value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                            else:
                                                value_34 = int(value_34)
                                            value_35 = int(value_34) & ((1 << 64) - 1)
                                            if value_35 < 0 or value_35 >= len(value_31.cells):
                                                raise PortableFault(1, None)
                                            value_36 = value_31.cells[value_35].get()
                                            value_37 = local_t2p_l7446_e7369aab17_0.get()
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            value_39 = local_t2p_l7451_91bf4d0743_11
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
                                            value_43 = value_36 > value_42
                                            value_29 = value_43
                                        value_44 = value_29
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_44:
                                        break
                                    try:
                                        def value_45():
                                            nonlocal local_t2p_l7451_91bf4d0743_11, local_t2p_l7452_663e6689e6_25
                                            try:
                                                value_46 = local_t2p_l7452_663e6689e6_25
                                                value_47 = value_46 - 1.0
                                                local_t2p_l7452_663e6689e6_25 = value_47
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_45()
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
                                value_48 = local_t2p_l7448_557152ab7f_5.get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = value_49.capacity
                                try:
                                    value_49.cells.append(_Cell(0.0))
                                    value_51 = len(value_49.cells)
                                    value_49.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                    if value_49.capacity != value_50:
                                        value_49.owner = object()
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
                                value_52 = local_t2p_l7450_d42bf9bcdd_10.get()
                                _stmt_stack[-1].append(value_52)
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = value_53.capacity
                                try:
                                    value_53.cells.append(_Cell(0.0))
                                    value_55 = len(value_53.cells)
                                    value_53.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                    if value_53.capacity != value_54:
                                        value_53.owner = object()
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
                            with _roots.heap.statement_context:
                                try:
                                    value_56 = local_t2p_l7448_557152ab7f_5.get()
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    value_58 = len(value_57.cells)
                                    value_59 = int(value_58) & ((1 << 64) - 1)
                                    value_60 = float(value_59)
                                    value_61 = value_60 - 1.0
                                    local_t2p_l7453_cba9a47d44_61 = value_61
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_63 = local_t2p_l7453_cba9a47d44_61
                                            value_64 = local_t2p_l7452_663e6689e6_25
                                            value_65 = value_63 > value_64
                                            value_66 = value_65
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_66:
                                            break
                                        try:
                                            def value_67():
                                                nonlocal local_t2p_l7451_91bf4d0743_11, local_t2p_l7452_663e6689e6_25, local_t2p_l7453_cba9a47d44_61
                                                try:
                                                    value_68 = None
                                                    try:
                                                        value_70 = local_t2p_l7448_557152ab7f_5.get()
                                                        if value_70 is None:
                                                            raise PortableFault(1, None)
                                                        value_71 = value_70.get()
                                                        value_69 = value_71
                                                    except PortableFault as value_72:
                                                        value_68 = value_72
                                                        value_69 = None
                                                    value_73 = local_t2p_l7453_cba9a47d44_61
                                                    value_74 = value_73
                                                    if math.isnan(value_74):
                                                        value_74 = 0
                                                    elif math.isinf(value_74):
                                                        value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                                    else:
                                                        value_74 = int(value_74)
                                                    value_75 = int(value_74) & ((1 << 64) - 1)
                                                    value_76 = local_t2p_l7448_557152ab7f_5.get()
                                                    if value_76 is None:
                                                        raise PortableFault(1, None)
                                                    value_77 = value_76.get()
                                                    value_78 = local_t2p_l7453_cba9a47d44_61
                                                    value_79 = value_78 - 1.0
                                                    value_80 = value_79
                                                    if math.isnan(value_80):
                                                        value_80 = 0
                                                    elif math.isinf(value_80):
                                                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                                    else:
                                                        value_80 = int(value_80)
                                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                                    if value_81 < 0 or value_81 >= len(value_77.cells):
                                                        raise PortableFault(1, None)
                                                    value_82 = value_77.cells[value_81].get()
                                                    if value_68 is not None:
                                                        raise value_68
                                                    if value_75 < 0 or value_75 >= len(value_69.cells):
                                                        raise PortableFault(1, None)
                                                    value_69.cells[value_75].value = value_82
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_83 = None
                                                    try:
                                                        value_85 = local_t2p_l7450_d42bf9bcdd_10.get()
                                                        if value_85 is None:
                                                            raise PortableFault(1, None)
                                                        value_86 = value_85.get()
                                                        value_84 = value_86
                                                    except PortableFault as value_87:
                                                        value_83 = value_87
                                                        value_84 = None
                                                    value_88 = local_t2p_l7453_cba9a47d44_61
                                                    value_89 = value_88
                                                    if math.isnan(value_89):
                                                        value_89 = 0
                                                    elif math.isinf(value_89):
                                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                    else:
                                                        value_89 = int(value_89)
                                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                                    value_91 = local_t2p_l7450_d42bf9bcdd_10.get()
                                                    if value_91 is None:
                                                        raise PortableFault(1, None)
                                                    value_92 = value_91.get()
                                                    value_93 = local_t2p_l7453_cba9a47d44_61
                                                    value_94 = value_93 - 1.0
                                                    value_95 = value_94
                                                    if math.isnan(value_95):
                                                        value_95 = 0
                                                    elif math.isinf(value_95):
                                                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                                    else:
                                                        value_95 = int(value_95)
                                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                                    if value_96 < 0 or value_96 >= len(value_92.cells):
                                                        raise PortableFault(1, None)
                                                    value_97 = value_92.cells[value_96].get()
                                                    if value_83 is not None:
                                                        raise value_83
                                                    if value_90 < 0 or value_90 >= len(value_84.cells):
                                                        raise PortableFault(1, None)
                                                    value_84.cells[value_90].value = value_97
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_67()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_98():
                                                nonlocal local_t2p_l7451_91bf4d0743_11, local_t2p_l7452_663e6689e6_25, local_t2p_l7453_cba9a47d44_61
                                                try:
                                                    value_99 = local_t2p_l7453_cba9a47d44_61
                                                    value_100 = value_99 - 1.0
                                                    local_t2p_l7453_cba9a47d44_61 = value_100
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_98()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_101 = None
                                try:
                                    value_103 = local_t2p_l7448_557152ab7f_5.get()
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.get()
                                    value_102 = value_104
                                except PortableFault as value_105:
                                    value_101 = value_105
                                    value_102 = None
                                value_106 = local_t2p_l7452_663e6689e6_25
                                value_107 = value_106
                                if math.isnan(value_107):
                                    value_107 = 0
                                elif math.isinf(value_107):
                                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                else:
                                    value_107 = int(value_107)
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                value_109 = local_t2p_l7446_e7369aab17_0.get()
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109.get()
                                value_111 = local_t2p_l7451_91bf4d0743_11
                                value_112 = value_111
                                if math.isnan(value_112):
                                    value_112 = 0
                                elif math.isinf(value_112):
                                    value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                else:
                                    value_112 = int(value_112)
                                value_113 = int(value_112) & ((1 << 64) - 1)
                                if value_113 < 0 or value_113 >= len(value_110.cells):
                                    raise PortableFault(1, None)
                                value_114 = value_110.cells[value_113].get()
                                if value_101 is not None:
                                    raise value_101
                                if value_108 < 0 or value_108 >= len(value_102.cells):
                                    raise PortableFault(1, None)
                                value_102.cells[value_108].value = value_114
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_115 = None
                                try:
                                    value_117 = local_t2p_l7450_d42bf9bcdd_10.get()
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_116 = value_118
                                except PortableFault as value_119:
                                    value_115 = value_119
                                    value_116 = None
                                value_120 = local_t2p_l7452_663e6689e6_25
                                value_121 = value_120
                                if math.isnan(value_121):
                                    value_121 = 0
                                elif math.isinf(value_121):
                                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                                else:
                                    value_121 = int(value_121)
                                value_122 = int(value_121) & ((1 << 64) - 1)
                                value_123 = local_t2p_l7446_e7369aab17_0.get()
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                value_125 = local_t2p_l7451_91bf4d0743_11
                                value_126 = value_125 + 1.0
                                value_127 = value_126
                                if math.isnan(value_127):
                                    value_127 = 0
                                elif math.isinf(value_127):
                                    value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                else:
                                    value_127 = int(value_127)
                                value_128 = int(value_127) & ((1 << 64) - 1)
                                if value_128 < 0 or value_128 >= len(value_124.cells):
                                    raise PortableFault(1, None)
                                value_129 = value_124.cells[value_128].get()
                                if value_115 is not None:
                                    raise value_115
                                if value_122 < 0 or value_122 >= len(value_116.cells):
                                    raise PortableFault(1, None)
                                value_116.cells[value_122].value = value_129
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
                                value_130 = local_t2p_l7451_91bf4d0743_11
                                value_131 = value_130 + 2.0
                                local_t2p_l7451_91bf4d0743_11 = value_131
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
                with _roots.heap.scope_context:
                    try:
                        value_132 = _Vector([], 0)
                        local_t2p_l7454_231733d3f2_132 = _roots.bind(_Cell(value_132))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = _roots.keep(local_t2p_l7454_231733d3f2_132)
                    value_135 = value_134
                local_t2p_l7455_42fb9f4f7a_135 = _roots.bind(_Cell(value_135))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7456_eaf9096689_136 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_138 = local_t2p_l7456_eaf9096689_136
                            value_139 = local_t2p_l7448_557152ab7f_5.get()
                            if value_139 is None:
                                raise PortableFault(1, None)
                            value_140 = value_139.get()
                            value_141 = len(value_140.cells)
                            value_142 = int(value_141) & ((1 << 64) - 1)
                            value_143 = float(value_142)
                            value_144 = value_138 < value_143
                            value_145 = value_144
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_145:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_146 = local_t2p_l7455_42fb9f4f7a_135.get()
                                _stmt_stack[-1].append(value_146)
                                if value_146 is None:
                                    raise PortableFault(1, None)
                                value_147 = value_146.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = len(value_147.cells)
                                value_149 = int(value_148) & ((1 << 64) - 1)
                                value_150 = float(value_149)
                                value_151 = value_150 > 0.0
                                value_152 = value_151
                                if value_151:
                                    value_153 = local_t2p_l7448_557152ab7f_5.get()
                                    _stmt_stack[-1].append(value_153)
                                    if value_153 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_153.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = local_t2p_l7456_eaf9096689_136
                                    value_156 = value_155
                                    if math.isnan(value_156):
                                        value_156 = 0
                                    elif math.isinf(value_156):
                                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                    else:
                                        value_156 = int(value_156)
                                    value_157 = int(value_156) & ((1 << 64) - 1)
                                    if value_157 < 0 or value_157 >= len(value_154.cells):
                                        raise PortableFault(1, None)
                                    value_158 = value_154.cells[value_157].get()
                                    value_159 = local_t2p_l7455_42fb9f4f7a_135.get()
                                    _stmt_stack[-1].append(value_159)
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l7455_42fb9f4f7a_135.get()
                                    _stmt_stack[-1].append(value_161)
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = len(value_162.cells)
                                    value_164 = int(value_163) & ((1 << 64) - 1)
                                    value_165 = float(value_164)
                                    value_166 = value_165 - 1.0
                                    value_167 = value_166
                                    if math.isnan(value_167):
                                        value_167 = 0
                                    elif math.isinf(value_167):
                                        value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                                    else:
                                        value_167 = int(value_167)
                                    value_168 = int(value_167) & ((1 << 64) - 1)
                                    if value_168 < 0 or value_168 >= len(value_160.cells):
                                        raise PortableFault(1, None)
                                    value_169 = value_160.cells[value_168].get()
                                    value_170 = value_169 + 1.0
                                    value_171 = value_158 <= value_170
                                    value_152 = value_171
                                if value_152:
                                    with _roots.heap.statement_context:
                                        value_172 = local_t2p_l7450_d42bf9bcdd_10.get()
                                        _stmt_stack[-1].append(value_172)
                                        if value_172 is None:
                                            raise PortableFault(1, None)
                                        value_173 = value_172.get()
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = local_t2p_l7456_eaf9096689_136
                                        value_175 = value_174
                                        if math.isnan(value_175):
                                            value_175 = 0
                                        elif math.isinf(value_175):
                                            value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                                        else:
                                            value_175 = int(value_175)
                                        value_176 = int(value_175) & ((1 << 64) - 1)
                                        if value_176 < 0 or value_176 >= len(value_173.cells):
                                            raise PortableFault(1, None)
                                        value_177 = value_173.cells[value_176].get()
                                        value_178 = local_t2p_l7455_42fb9f4f7a_135.get()
                                        _stmt_stack[-1].append(value_178)
                                        if value_178 is None:
                                            raise PortableFault(1, None)
                                        value_179 = value_178.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = local_t2p_l7455_42fb9f4f7a_135.get()
                                        _stmt_stack[-1].append(value_180)
                                        if value_180 is None:
                                            raise PortableFault(1, None)
                                        value_181 = value_180.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = len(value_181.cells)
                                        value_183 = int(value_182) & ((1 << 64) - 1)
                                        value_184 = float(value_183)
                                        value_185 = value_184 - 1.0
                                        value_186 = value_185
                                        if math.isnan(value_186):
                                            value_186 = 0
                                        elif math.isinf(value_186):
                                            value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                                        else:
                                            value_186 = int(value_186)
                                        value_187 = int(value_186) & ((1 << 64) - 1)
                                        if value_187 < 0 or value_187 >= len(value_179.cells):
                                            raise PortableFault(1, None)
                                        value_188 = value_179.cells[value_187].get()
                                        value_189 = value_177 > value_188
                                        if value_189:
                                            def value_190():
                                                nonlocal local_t2p_l7456_eaf9096689_136
                                                try:
                                                    value_191 = None
                                                    try:
                                                        value_193 = local_t2p_l7455_42fb9f4f7a_135.get()
                                                        if value_193 is None:
                                                            raise PortableFault(1, None)
                                                        value_194 = value_193.get()
                                                        value_192 = value_194
                                                    except PortableFault as value_195:
                                                        value_191 = value_195
                                                        value_192 = None
                                                    value_196 = local_t2p_l7455_42fb9f4f7a_135.get()
                                                    if value_196 is None:
                                                        raise PortableFault(1, None)
                                                    value_197 = value_196.get()
                                                    value_198 = len(value_197.cells)
                                                    value_199 = int(value_198) & ((1 << 64) - 1)
                                                    value_200 = float(value_199)
                                                    value_201 = value_200 - 1.0
                                                    value_202 = value_201
                                                    if math.isnan(value_202):
                                                        value_202 = 0
                                                    elif math.isinf(value_202):
                                                        value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                                                    else:
                                                        value_202 = int(value_202)
                                                    value_203 = int(value_202) & ((1 << 64) - 1)
                                                    value_204 = local_t2p_l7450_d42bf9bcdd_10.get()
                                                    if value_204 is None:
                                                        raise PortableFault(1, None)
                                                    value_205 = value_204.get()
                                                    value_206 = local_t2p_l7456_eaf9096689_136
                                                    value_207 = value_206
                                                    if math.isnan(value_207):
                                                        value_207 = 0
                                                    elif math.isinf(value_207):
                                                        value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                                    else:
                                                        value_207 = int(value_207)
                                                    value_208 = int(value_207) & ((1 << 64) - 1)
                                                    if value_208 < 0 or value_208 >= len(value_205.cells):
                                                        raise PortableFault(1, None)
                                                    value_209 = value_205.cells[value_208].get()
                                                    if value_191 is not None:
                                                        raise value_191
                                                    if value_203 < 0 or value_203 >= len(value_192.cells):
                                                        raise PortableFault(1, None)
                                                    value_192.cells[value_203].value = value_209
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_190()
                                        else:
                                            pass
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_210 = local_t2p_l7455_42fb9f4f7a_135.get()
                                        _stmt_stack[-1].append(value_210)
                                        if value_210 is None:
                                            raise PortableFault(1, None)
                                        value_211 = value_210.get()
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = local_t2p_l7448_557152ab7f_5.get()
                                        _stmt_stack[-1].append(value_212)
                                        if value_212 is None:
                                            raise PortableFault(1, None)
                                        value_213 = value_212.get()
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = local_t2p_l7456_eaf9096689_136
                                        value_215 = value_214
                                        if math.isnan(value_215):
                                            value_215 = 0
                                        elif math.isinf(value_215):
                                            value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                        else:
                                            value_215 = int(value_215)
                                        value_216 = int(value_215) & ((1 << 64) - 1)
                                        if value_216 < 0 or value_216 >= len(value_213.cells):
                                            raise PortableFault(1, None)
                                        value_217 = value_213.cells[value_216].get()
                                        value_218 = value_211.capacity
                                        try:
                                            value_211.cells.append(_Cell(value_217))
                                            value_219 = len(value_211.cells)
                                            value_211.capacity = value_218 if value_219 <= value_218 else max(value_219, max(1, value_218 * 2))
                                            if value_211.capacity != value_218:
                                                value_211.owner = object()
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
                                        value_220 = local_t2p_l7455_42fb9f4f7a_135.get()
                                        _stmt_stack[-1].append(value_220)
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = local_t2p_l7450_d42bf9bcdd_10.get()
                                        _stmt_stack[-1].append(value_222)
                                        if value_222 is None:
                                            raise PortableFault(1, None)
                                        value_223 = value_222.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = local_t2p_l7456_eaf9096689_136
                                        value_225 = value_224
                                        if math.isnan(value_225):
                                            value_225 = 0
                                        elif math.isinf(value_225):
                                            value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                                        else:
                                            value_225 = int(value_225)
                                        value_226 = int(value_225) & ((1 << 64) - 1)
                                        if value_226 < 0 or value_226 >= len(value_223.cells):
                                            raise PortableFault(1, None)
                                        value_227 = value_223.cells[value_226].get()
                                        value_228 = value_221.capacity
                                        try:
                                            value_221.cells.append(_Cell(value_227))
                                            value_229 = len(value_221.cells)
                                            value_221.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                            if value_221.capacity != value_228:
                                                value_221.owner = object()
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
                                value_230 = local_t2p_l7456_eaf9096689_136
                                value_231 = value_230 + 1.0
                                local_t2p_l7456_eaf9096689_136 = value_231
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
                value_232 = local_t2p_l7455_42fb9f4f7a_135.get()
                _roots.operands[0].append(value_232)
                return value_232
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

_linked_fn_t2p_rt_regexp_ts_regExpExecMethod_39855__cf8c430a13 = False
def fn_t2p_rt_regexp_ts_regExpExecMethod_39855__cf8c430a13(state, local_t2p_l7649_dd59f00b36_0, local_t2p_l7650_6965fc361c_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExecMethod_39855__cf8c430a13"
    global _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_39855__cf8c430a13, unit_4fb770ef35bb, unit_881de94e997a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_39855__cf8c430a13:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_39855__cf8c430a13 = True
    with state._heap.frame(state, (local_t2p_l7649_dd59f00b36_0, local_t2p_l7650_6965fc361c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7649_dd59f00b36_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("exec")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_881de94e997a.fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7649_dd59f00b36_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7650_6965fc361c_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 > 0.0
                if value_16:
                    value_18 = local_t2p_l7650_6965fc361c_1.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = 0.0
                    if math.isnan(value_20):
                        value_20 = 0
                    elif math.isinf(value_20):
                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                    else:
                        value_20 = int(value_20)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    if value_21 < 0 or value_21 >= len(value_19.cells):
                        raise PortableFault(1, None)
                    value_22 = value_19.cells[value_21].get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_17 = value_23
                else:
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_24)
                    value_17 = value_24
                value_25 = _Cell(value_17)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469(state, value_10, value_27)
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

_linked_fn_t2p_rt_regexp_ts_regExpTest_40042____eddf282900 = False
def fn_t2p_rt_regexp_ts_regExpTest_40042____eddf282900(state, local_t2p_l7651_33625f5a10_0, local_t2p_l7652_2a7c323ae3_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpTest_40042____eddf282900"
    global _linked_fn_t2p_rt_regexp_ts_regExpTest_40042____eddf282900, unit_5229676a188f, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_f3e69b8f1871, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpTest_40042____eddf282900:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpTest_40042____eddf282900 = True
    with state._heap.frame(state, (local_t2p_l7651_33625f5a10_0, local_t2p_l7652_2a7c323ae3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7651_33625f5a10_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l7651_33625f5a10_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_receiverText_32943____3bcc1a63a3(state, value_8)
                        value_10 = "Method RegExp.prototype.test called on incompatible receiver " + value_9
                        value_11 = value_10 + ""
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l7652_2a7c323ae3_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 > 0.0
                if value_19:
                    value_21 = local_t2p_l7652_2a7c323ae3_1.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = 0.0
                    if math.isnan(value_23):
                        value_23 = 0
                    elif math.isinf(value_23):
                        value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                    else:
                        value_23 = int(value_23)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    if value_24 < 0 or value_24 >= len(value_22.cells):
                        raise PortableFault(1, None)
                    value_25 = value_22.cells[value_24].get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_20 = value_26
                else:
                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_27)
                    value_20 = value_27
                value_28 = _Cell(value_20)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_28)
                local_t2p_l7653_82bdffef92_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l7651_33625f5a10_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("exec")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l7654_259862d160_35 = value_35
                _roots.scopes[-1].append(local_t2p_l7654_259862d160_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l7654_259862d160_35
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_39)
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l7654_259862d160_35
                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_5229676a188f.fn_t2p_rt_regexp_ts_isBuiltinExec_39779____d50add7f9b(state, value_44)
                    value_46 = not (value_45)
                    value_41 = value_46
                if value_41:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l7654_259862d160_35
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l7651_33625f5a10_0.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = local_t2p_l7653_82bdffef92_29
                                    value_54 = value_53
                                    value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_54,))
                                    value_56 = _Cell(value_55)
                                    value_57 = _Vector([value_56], 1)
                                    local_t2p_l7655_987c422b29_57 = _roots.bind(_Cell(value_57))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_59 = _roots.keep(local_t2p_l7655_987c422b29_57)
                                value_60 = value_59
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_49, value_52, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l7656_9d12d654a5_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l7656_9d12d654a5_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l7656_9d12d654a5_62
                            value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                            value_66 = value_65 != 6
                            value_67 = value_66
                            if value_66:
                                value_68 = local_t2p_l7656_9d12d654a5_62
                                value_69 = _storage._read_tag_37f69ecb266d05(value_68, _roots.operands[-1])
                                value_70 = value_69 != 1
                                value_67 = value_70
                            if value_67:
                                _stmt_stack.append([])
                                try:
                                    value_71 = _Cell("RegExp exec method returned something other than an Object or null")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    _roots.operands[0].append(value_72)
                                    return value_72
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_73 = local_t2p_l7656_9d12d654a5_62
                            value_74 = _storage._read_tag_37f69ecb266d05(value_73, None)
                            value_75 = value_74 != 1
                            value_76 = value_75
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_76,))
                            _roots.operands[0].append(value_77)
                            return value_77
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
                value_78 = local_t2p_l7651_33625f5a10_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l7653_82bdffef92_29
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda(state, value_80, value_82)
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = len(value_84.cells)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = float(value_86)
                value_88 = value_87 > 0.0
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_89,))
                _stmt_stack[-1].append(value_90)
                _roots.operands[0].append(value_90)
                return value_90
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0 = False
def fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0(state, local_t2p_l7701_17e4be6839_0, local_t2p_l7702_9d726b038f_1, local_t2p_l7703_26b7649aa9_2, local_t2p_l7704_a467ff8327_3, local_t2p_l7705_987aeef376_4, local_t2p_l7706_68fc7b67f8_5, local_t2p_l7707_08e6383135_6) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0"
    global _linked_fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0, unit_8bbb157562b1, unit_de618a50001c, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0 = True
    with state._heap.frame(state, (local_t2p_l7701_17e4be6839_0, local_t2p_l7702_9d726b038f_1, local_t2p_l7703_26b7649aa9_2, local_t2p_l7704_a467ff8327_3, local_t2p_l7705_987aeef376_4, local_t2p_l7706_68fc7b67f8_5, local_t2p_l7707_08e6383135_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l7703_26b7649aa9_2.get()
                value_9 = local_t2p_l7701_17e4be6839_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_8 + value_13
                local_t2p_l7708_07aebb5cfc_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l7704_a467ff8327_3.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                local_t2p_l7709_df400f6eab_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7710_134ff3ffd3_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l7710_134ff3ffd3_21
                            value_24 = local_t2p_l7706_68fc7b67f8_5.get()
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
                            try:
                                value_31 = local_t2p_l7706_68fc7b67f8_5.get()
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                value_33 = local_t2p_l7710_134ff3ffd3_21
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
                                local_t2p_l7711_3eceba7a5d_36 = value_36
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l7711_3eceba7a5d_36
                                value_39 = value_38 != 36.0
                                value_40 = value_39
                                if not value_39:
                                    value_41 = local_t2p_l7710_134ff3ffd3_21
                                    value_42 = value_41 + 1.0
                                    value_43 = local_t2p_l7706_68fc7b67f8_5.get()
                                    _stmt_stack[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = len(value_44.cells)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    value_47 = float(value_46)
                                    value_48 = value_42 >= value_47
                                    value_40 = value_48
                                if value_40:
                                    _stmt_stack.append([])
                                    try:
                                        value_49 = local_t2p_l7707_08e6383135_6.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l7711_3eceba7a5d_36
                                        value_52 = value_50.capacity
                                        try:
                                            value_50.cells.append(_Cell(value_51))
                                            value_53 = len(value_50.cells)
                                            value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_50.capacity != value_52:
                                                value_50.owner = object()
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
                            try:
                                value_54 = local_t2p_l7706_68fc7b67f8_5.get()
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                value_56 = local_t2p_l7710_134ff3ffd3_21
                                value_57 = value_56 + 1.0
                                value_58 = value_57
                                if math.isnan(value_58):
                                    value_58 = 0
                                elif math.isinf(value_58):
                                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                else:
                                    value_58 = int(value_58)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                if value_59 < 0 or value_59 >= len(value_55.cells):
                                    raise PortableFault(1, None)
                                value_60 = value_55.cells[value_59].get()
                                local_t2p_l7712_3aae2518b3_60 = value_60
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l7712_3aae2518b3_60
                                value_63 = value_62 == 36.0
                                if value_63:
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l7707_08e6383135_6.get()
                                        _stmt_stack[-1].append(value_64)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = value_65.capacity
                                        try:
                                            value_65.cells.append(_Cell(36.0))
                                            value_67 = len(value_65.cells)
                                            value_65.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                                            if value_65.capacity != value_66:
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
                                    try:
                                        value_68 = local_t2p_l7710_134ff3ffd3_21
                                        value_69 = value_68 + 1.0
                                        local_t2p_l7710_134ff3ffd3_21 = value_69
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l7712_3aae2518b3_60
                                        value_71 = value_70 == 38.0
                                        if value_71:
                                            def value_72():
                                                nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60
                                                _stmt_stack.append([])
                                                try:
                                                    value_73 = local_t2p_l7707_08e6383135_6.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = local_t2p_l7701_17e4be6839_0.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_74, value_76)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_78 = local_t2p_l7710_134ff3ffd3_21
                                                    value_79 = value_78 + 1.0
                                                    local_t2p_l7710_134ff3ffd3_21 = value_79
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_72()
                                        else:
                                            def value_80():
                                                nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60
                                                with _roots.heap.statement_context:
                                                    value_81 = local_t2p_l7712_3aae2518b3_60
                                                    value_82 = value_81 == 96.0
                                                    if value_82:
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l7713_d05b820db2_82 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_84 = local_t2p_l7713_d05b820db2_82
                                                                        value_85 = local_t2p_l7703_26b7649aa9_2.get()
                                                                        value_86 = value_84 < value_85
                                                                        value_87 = value_86
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_87:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_88 = local_t2p_l7707_08e6383135_6.get()
                                                                            _stmt_stack[-1].append(value_88)
                                                                            if value_88 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_89 = value_88.get()
                                                                            _stmt_stack[-1].append(value_89)
                                                                            value_90 = local_t2p_l7702_9d726b038f_1.get()
                                                                            _stmt_stack[-1].append(value_90)
                                                                            if value_90 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_91 = value_90.get()
                                                                            _stmt_stack[-1].append(value_91)
                                                                            value_92 = local_t2p_l7713_d05b820db2_82
                                                                            value_93 = value_92
                                                                            if math.isnan(value_93):
                                                                                value_93 = 0
                                                                            elif math.isinf(value_93):
                                                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                                            else:
                                                                                value_93 = int(value_93)
                                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                                            if value_94 < 0 or value_94 >= len(value_91.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_95 = value_91.cells[value_94].get()
                                                                            value_96 = value_89.capacity
                                                                            try:
                                                                                value_89.cells.append(_Cell(value_95))
                                                                                value_97 = len(value_89.cells)
                                                                                value_89.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                                                                                if value_89.capacity != value_96:
                                                                                    value_89.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_98 = local_t2p_l7713_d05b820db2_82
                                                                            value_99 = value_98 + 1.0
                                                                            local_t2p_l7713_d05b820db2_82 = value_99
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
                                                            value_100 = local_t2p_l7710_134ff3ffd3_21
                                                            value_101 = value_100 + 1.0
                                                            local_t2p_l7710_134ff3ffd3_21 = value_101
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l7712_3aae2518b3_60
                                                            value_103 = value_102 == 39.0
                                                            if value_103:
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        value_104 = local_t2p_l7708_07aebb5cfc_14
                                                                        local_t2p_l7714_b828162b5b_104 = value_104
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_106 = local_t2p_l7714_b828162b5b_104
                                                                                value_107 = local_t2p_l7702_9d726b038f_1.get()
                                                                                if value_107 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_108 = value_107.get()
                                                                                value_109 = len(value_108.cells)
                                                                                value_110 = int(value_109) & ((1 << 64) - 1)
                                                                                value_111 = float(value_110)
                                                                                value_112 = value_106 < value_111
                                                                                value_113 = value_112
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_113:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_114 = local_t2p_l7707_08e6383135_6.get()
                                                                                    _stmt_stack[-1].append(value_114)
                                                                                    if value_114 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_115 = value_114.get()
                                                                                    _stmt_stack[-1].append(value_115)
                                                                                    value_116 = local_t2p_l7702_9d726b038f_1.get()
                                                                                    _stmt_stack[-1].append(value_116)
                                                                                    if value_116 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_117 = value_116.get()
                                                                                    _stmt_stack[-1].append(value_117)
                                                                                    value_118 = local_t2p_l7714_b828162b5b_104
                                                                                    value_119 = value_118
                                                                                    if math.isnan(value_119):
                                                                                        value_119 = 0
                                                                                    elif math.isinf(value_119):
                                                                                        value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                                                                    else:
                                                                                        value_119 = int(value_119)
                                                                                    value_120 = int(value_119) & ((1 << 64) - 1)
                                                                                    if value_120 < 0 or value_120 >= len(value_117.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_121 = value_117.cells[value_120].get()
                                                                                    value_122 = value_115.capacity
                                                                                    try:
                                                                                        value_115.cells.append(_Cell(value_121))
                                                                                        value_123 = len(value_115.cells)
                                                                                        value_115.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                                                                        if value_115.capacity != value_122:
                                                                                            value_115.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_124 = local_t2p_l7714_b828162b5b_104
                                                                                    value_125 = value_124 + 1.0
                                                                                    local_t2p_l7714_b828162b5b_104 = value_125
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
                                                                    value_126 = local_t2p_l7710_134ff3ffd3_21
                                                                    value_127 = value_126 + 1.0
                                                                    local_t2p_l7710_134ff3ffd3_21 = value_127
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_128 = local_t2p_l7712_3aae2518b3_60
                                                                    value_129 = value_128 >= 48.0
                                                                    value_130 = value_129
                                                                    if value_129:
                                                                        value_131 = local_t2p_l7712_3aae2518b3_60
                                                                        value_132 = value_131 <= 57.0
                                                                        value_130 = value_132
                                                                    if value_130:
                                                                        try:
                                                                            value_133 = local_t2p_l7712_3aae2518b3_60
                                                                            value_134 = value_133 - 48.0
                                                                            local_t2p_l7715_ed1cb15100_134 = value_134
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            local_t2p_l7716_327f12c450_135 = 1.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_137 = local_t2p_l7710_134ff3ffd3_21
                                                                            value_138 = value_137 + 2.0
                                                                            value_139 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                            _stmt_stack[-1].append(value_139)
                                                                            if value_139 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139.get()
                                                                            _stmt_stack[-1].append(value_140)
                                                                            value_141 = len(value_140.cells)
                                                                            value_142 = int(value_141) & ((1 << 64) - 1)
                                                                            value_143 = float(value_142)
                                                                            value_144 = value_138 < value_143
                                                                            value_145 = value_144
                                                                            if value_144:
                                                                                value_146 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                _stmt_stack[-1].append(value_146)
                                                                                if value_146 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_147 = value_146.get()
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = local_t2p_l7710_134ff3ffd3_21
                                                                                value_149 = value_148 + 2.0
                                                                                value_150 = value_149
                                                                                if math.isnan(value_150):
                                                                                    value_150 = 0
                                                                                elif math.isinf(value_150):
                                                                                    value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                                                                else:
                                                                                    value_150 = int(value_150)
                                                                                value_151 = int(value_150) & ((1 << 64) - 1)
                                                                                if value_151 < 0 or value_151 >= len(value_147.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_152 = value_147.cells[value_151].get()
                                                                                value_153 = value_152 >= 48.0
                                                                                value_145 = value_153
                                                                            value_154 = value_145
                                                                            if value_145:
                                                                                value_155 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                _stmt_stack[-1].append(value_155)
                                                                                if value_155 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_156 = value_155.get()
                                                                                _stmt_stack[-1].append(value_156)
                                                                                value_157 = local_t2p_l7710_134ff3ffd3_21
                                                                                value_158 = value_157 + 2.0
                                                                                value_159 = value_158
                                                                                if math.isnan(value_159):
                                                                                    value_159 = 0
                                                                                elif math.isinf(value_159):
                                                                                    value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                                                                else:
                                                                                    value_159 = int(value_159)
                                                                                value_160 = int(value_159) & ((1 << 64) - 1)
                                                                                if value_160 < 0 or value_160 >= len(value_156.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_161 = value_156.cells[value_160].get()
                                                                                value_162 = value_161 <= 57.0
                                                                                value_154 = value_162
                                                                            if value_154:
                                                                                try:
                                                                                    value_163 = local_t2p_l7715_ed1cb15100_134
                                                                                    value_164 = value_163 * 10.0
                                                                                    value_165 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                    if value_165 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_166 = value_165.get()
                                                                                    value_167 = local_t2p_l7710_134ff3ffd3_21
                                                                                    value_168 = value_167 + 2.0
                                                                                    value_169 = value_168
                                                                                    if math.isnan(value_169):
                                                                                        value_169 = 0
                                                                                    elif math.isinf(value_169):
                                                                                        value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                                                                    else:
                                                                                        value_169 = int(value_169)
                                                                                    value_170 = int(value_169) & ((1 << 64) - 1)
                                                                                    if value_170 < 0 or value_170 >= len(value_166.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_171 = value_166.cells[value_170].get()
                                                                                    value_172 = value_171 - 48.0
                                                                                    value_173 = value_164 + value_172
                                                                                    local_t2p_l7717_594a4036fe_173 = value_173
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_175 = local_t2p_l7717_594a4036fe_173
                                                                                    value_176 = value_175 >= 1.0
                                                                                    value_177 = value_176
                                                                                    if value_176:
                                                                                        value_178 = local_t2p_l7717_594a4036fe_173
                                                                                        value_179 = local_t2p_l7709_df400f6eab_20
                                                                                        value_180 = value_178 <= value_179
                                                                                        value_177 = value_180
                                                                                    if value_177:
                                                                                        def value_181():
                                                                                            nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60, local_t2p_l7715_ed1cb15100_134, local_t2p_l7716_327f12c450_135, local_t2p_l7717_594a4036fe_173
                                                                                            try:
                                                                                                value_182 = local_t2p_l7717_594a4036fe_173
                                                                                                local_t2p_l7715_ed1cb15100_134 = value_182
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            try:
                                                                                                local_t2p_l7716_327f12c450_135 = 2.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_181()
                                                                                    else:
                                                                                        pass
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_183 = local_t2p_l7715_ed1cb15100_134
                                                                            value_184 = value_183 >= 1.0
                                                                            value_185 = value_184
                                                                            if value_184:
                                                                                value_186 = local_t2p_l7715_ed1cb15100_134
                                                                                value_187 = local_t2p_l7709_df400f6eab_20
                                                                                value_188 = value_186 <= value_187
                                                                                value_185 = value_188
                                                                            if value_185:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_189 = local_t2p_l7704_a467ff8327_3.get()
                                                                                        if value_189 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_190 = value_189.get()
                                                                                        value_191 = local_t2p_l7715_ed1cb15100_134
                                                                                        value_192 = value_191 - 1.0
                                                                                        value_193 = value_192
                                                                                        if math.isnan(value_193):
                                                                                            value_193 = 0
                                                                                        elif math.isinf(value_193):
                                                                                            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                                                                        else:
                                                                                            value_193 = int(value_193)
                                                                                        value_194 = int(value_193) & ((1 << 64) - 1)
                                                                                        if value_194 < 0 or value_194 >= len(value_190.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_195 = value_190.cells[value_194].get()
                                                                                        value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                                                                                        local_t2p_l7718_611dcb08bb_196 = _roots.bind(_Cell(value_196))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_198 = local_t2p_l7718_611dcb08bb_196.get()
                                                                                        _stmt_stack[-1].append(value_198)
                                                                                        value_199 = _storage._read_tag_37f69ecb266d05(value_198, _roots.operands[-1])
                                                                                        value_200 = value_199 != 0
                                                                                        if value_200:
                                                                                            def value_201():
                                                                                                nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60, local_t2p_l7715_ed1cb15100_134, local_t2p_l7716_327f12c450_135
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_202 = local_t2p_l7707_08e6383135_6.get()
                                                                                                    _stmt_stack[-1].append(value_202)
                                                                                                    value_203 = _Cell(value_202)
                                                                                                    _stmt_stack[-1].append(value_203)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_204 = local_t2p_l7718_611dcb08bb_196.get()
                                                                                                            _stmt_stack[-1].append(value_204)
                                                                                                            value_205 = _storage._copy_37f69ecb266d05(value_204, False)
                                                                                                            _stmt_stack[-1].append(value_205)
                                                                                                            value_206 = _Cell(value_205)
                                                                                                            _stmt_stack[-1].append(value_206)
                                                                                                            value_207 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_206)
                                                                                                            value_208 = value_207.encode('utf-16-le')
                                                                                                            def value_209(raw):
                                                                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                                            value_210 = _roots.keep(value_209(value_208))
                                                                                                            local_t2p_l7719_928a018c8f_210 = _roots.bind(_Cell(value_210))
                                                                                                        value_212 = _roots.keep(local_t2p_l7719_928a018c8f_210)
                                                                                                        value_213 = value_212
                                                                                                    value_214 = _Cell(value_213)
                                                                                                    _stmt_stack[-1].append(value_214)
                                                                                                    value_215 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_203, value_214)
                                                                                            value_201()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_216 = local_t2p_l7710_134ff3ffd3_21
                                                                                        value_217 = local_t2p_l7716_327f12c450_135
                                                                                        value_218 = value_216 + value_217
                                                                                        local_t2p_l7710_134ff3ffd3_21 = value_218
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_219 = local_t2p_l7707_08e6383135_6.get()
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    if value_219 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_220 = value_219.get()
                                                                                    _stmt_stack[-1].append(value_220)
                                                                                    value_221 = local_t2p_l7711_3eceba7a5d_36
                                                                                    value_222 = value_220.capacity
                                                                                    try:
                                                                                        value_220.cells.append(_Cell(value_221))
                                                                                        value_223 = len(value_220.cells)
                                                                                        value_220.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                                                                                        if value_220.capacity != value_222:
                                                                                            value_220.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_224 = local_t2p_l7712_3aae2518b3_60
                                                                            value_225 = value_224 == 60.0
                                                                            value_226 = value_225
                                                                            if value_225:
                                                                                value_227 = local_t2p_l7705_987aeef376_4.get()
                                                                                _stmt_stack[-1].append(value_227)
                                                                                value_228 = _storage._read_tag_37f69ecb266d05(value_227, _roots.operands[-1])
                                                                                value_229 = value_228 != 0
                                                                                value_226 = value_229
                                                                            if value_226:
                                                                                try:
                                                                                    value_230 = local_t2p_l7710_134ff3ffd3_21
                                                                                    value_231 = value_230 + 2.0
                                                                                    local_t2p_l7720_870006be69_231 = value_231
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_233 = local_t2p_l7720_870006be69_231
                                                                                            value_234 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                            if value_234 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_235 = value_234.get()
                                                                                            value_236 = len(value_235.cells)
                                                                                            value_237 = int(value_236) & ((1 << 64) - 1)
                                                                                            value_238 = float(value_237)
                                                                                            value_239 = value_233 < value_238
                                                                                            value_240 = value_239
                                                                                            if value_239:
                                                                                                value_241 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                                if value_241 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_242 = value_241.get()
                                                                                                value_243 = local_t2p_l7720_870006be69_231
                                                                                                value_244 = value_243
                                                                                                if math.isnan(value_244):
                                                                                                    value_244 = 0
                                                                                                elif math.isinf(value_244):
                                                                                                    value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                                                                                                else:
                                                                                                    value_244 = int(value_244)
                                                                                                value_245 = int(value_244) & ((1 << 64) - 1)
                                                                                                if value_245 < 0 or value_245 >= len(value_242.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_246 = value_242.cells[value_245].get()
                                                                                                value_247 = value_246 != 62.0
                                                                                                value_240 = value_247
                                                                                            value_248 = value_240
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        if not value_248:
                                                                                            break
                                                                                        try:
                                                                                            def value_249():
                                                                                                nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60, local_t2p_l7720_870006be69_231
                                                                                                try:
                                                                                                    value_250 = local_t2p_l7720_870006be69_231
                                                                                                    value_251 = value_250 + 1.0
                                                                                                    local_t2p_l7720_870006be69_231 = value_251
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_249()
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
                                                                                    value_252 = local_t2p_l7720_870006be69_231
                                                                                    value_253 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                    _stmt_stack[-1].append(value_253)
                                                                                    if value_253 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_254 = value_253.get()
                                                                                    _stmt_stack[-1].append(value_254)
                                                                                    value_255 = len(value_254.cells)
                                                                                    value_256 = int(value_255) & ((1 << 64) - 1)
                                                                                    value_257 = float(value_256)
                                                                                    value_258 = value_252 >= value_257
                                                                                    if value_258:
                                                                                        def value_259():
                                                                                            nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60, local_t2p_l7720_870006be69_231
                                                                                            with _roots.heap.statement_context:
                                                                                                value_260 = local_t2p_l7707_08e6383135_6.get()
                                                                                                _stmt_stack[-1].append(value_260)
                                                                                                if value_260 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_261 = value_260.get()
                                                                                                _stmt_stack[-1].append(value_261)
                                                                                                value_262 = local_t2p_l7711_3eceba7a5d_36
                                                                                                value_263 = value_261.capacity
                                                                                                try:
                                                                                                    value_261.cells.append(_Cell(value_262))
                                                                                                    value_264 = len(value_261.cells)
                                                                                                    value_261.capacity = value_263 if value_264 <= value_263 else max(value_264, max(1, value_263 * 2))
                                                                                                    if value_261.capacity != value_263:
                                                                                                        value_261.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                        value_259()
                                                                                    else:
                                                                                        def value_265():
                                                                                            nonlocal local_t2p_l7708_07aebb5cfc_14, local_t2p_l7709_df400f6eab_20, local_t2p_l7710_134ff3ffd3_21, local_t2p_l7711_3eceba7a5d_36, local_t2p_l7712_3aae2518b3_60, local_t2p_l7720_870006be69_231
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_266 = local_t2p_l7705_987aeef376_4.get()
                                                                                                    _stmt_stack[-1].append(value_266)
                                                                                                    value_267 = _storage._copy_37f69ecb266d05(value_266, False)
                                                                                                    _stmt_stack[-1].append(value_267)
                                                                                                    value_268 = _Cell(value_267)
                                                                                                    _stmt_stack[-1].append(value_268)
                                                                                                    value_269 = local_t2p_l7706_68fc7b67f8_5.get()
                                                                                                    _stmt_stack[-1].append(value_269)
                                                                                                    if value_269 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_270 = value_269.get()
                                                                                                    _stmt_stack[-1].append(value_270)
                                                                                                    value_271 = local_t2p_l7710_134ff3ffd3_21
                                                                                                    value_272 = value_271 + 2.0
                                                                                                    value_273 = value_272
                                                                                                    if math.isnan(value_273):
                                                                                                        value_273 = 0
                                                                                                    elif math.isinf(value_273):
                                                                                                        value_273 = ((1 << 64) - 1) if value_273 > 0 else 0
                                                                                                    else:
                                                                                                        value_273 = int(value_273)
                                                                                                    value_274 = int(value_273) & ((1 << 64) - 1)
                                                                                                    value_275 = local_t2p_l7720_870006be69_231
                                                                                                    value_276 = value_275
                                                                                                    if math.isnan(value_276):
                                                                                                        value_276 = 0
                                                                                                    elif math.isinf(value_276):
                                                                                                        value_276 = ((1 << 64) - 1) if value_276 > 0 else 0
                                                                                                    else:
                                                                                                        value_276 = int(value_276)
                                                                                                    value_277 = int(value_276) & ((1 << 64) - 1)
                                                                                                    if value_274 < 0 or value_277 < value_274 or value_277 > len(value_270.cells):
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_278 = _roots.keep(bytearray())
                                                                                                    for value_279 in range(value_274, value_277):
                                                                                                        value_280 = _roots.keep(value_270.cells[value_279].get())
                                                                                                        if not (0 <= value_280 <= 65535) or int(value_280) != value_280:
                                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                        value_281 = int(value_280)
                                                                                                        value_278.append(value_281 & 255)
                                                                                                        value_278.append(value_281 >> 8)
                                                                                                    try:
                                                                                                        value_282 = value_278.decode('utf-16-le')
                                                                                                    except UnicodeDecodeError:
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_283 = _Cell(value_282)
                                                                                                    _stmt_stack[-1].append(value_283)
                                                                                                    value_284 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_268, value_283)
                                                                                                    _stmt_stack[-1].append(value_284)
                                                                                                    local_t2p_l7721_6124e42494_284 = value_284
                                                                                                    _roots.scopes[-1].append(local_t2p_l7721_6124e42494_284)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_286 = local_t2p_l7721_6124e42494_284
                                                                                                    value_287 = _storage._read_tag_37f69ecb266d05(value_286, _roots.operands[-1])
                                                                                                    value_288 = value_287 != 0
                                                                                                    if value_288:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_289 = local_t2p_l7707_08e6383135_6.get()
                                                                                                            _stmt_stack[-1].append(value_289)
                                                                                                            value_290 = _Cell(value_289)
                                                                                                            _stmt_stack[-1].append(value_290)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_291 = local_t2p_l7721_6124e42494_284
                                                                                                                    value_292 = _storage._copy_37f69ecb266d05(value_291, False)
                                                                                                                    _stmt_stack[-1].append(value_292)
                                                                                                                    value_293 = _Cell(value_292)
                                                                                                                    _stmt_stack[-1].append(value_293)
                                                                                                                    value_294 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_293)
                                                                                                                    value_295 = value_294.encode('utf-16-le')
                                                                                                                    def value_296(raw):
                                                                                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                                                    value_297 = _roots.keep(value_296(value_295))
                                                                                                                    local_t2p_l7722_25b33ece3a_297 = _roots.bind(_Cell(value_297))
                                                                                                                value_299 = _roots.keep(local_t2p_l7722_25b33ece3a_297)
                                                                                                                value_300 = value_299
                                                                                                            value_301 = _Cell(value_300)
                                                                                                            _stmt_stack[-1].append(value_301)
                                                                                                            value_302 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_290, value_301)
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    value_303 = local_t2p_l7720_870006be69_231
                                                                                                    local_t2p_l7710_134ff3ffd3_21 = value_303
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                        value_265()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_304 = local_t2p_l7707_08e6383135_6.get()
                                                                                    _stmt_stack[-1].append(value_304)
                                                                                    if value_304 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_305 = value_304.get()
                                                                                    _stmt_stack[-1].append(value_305)
                                                                                    value_306 = local_t2p_l7711_3eceba7a5d_36
                                                                                    value_307 = value_305.capacity
                                                                                    try:
                                                                                        value_305.cells.append(_Cell(value_306))
                                                                                        value_308 = len(value_305.cells)
                                                                                        value_305.capacity = value_307 if value_308 <= value_307 else max(value_308, max(1, value_307 * 2))
                                                                                        if value_305.capacity != value_307:
                                                                                            value_305.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                            value_80()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_309 = local_t2p_l7710_134ff3ffd3_21
                                value_310 = value_309 + 1.0
                                local_t2p_l7710_134ff3ffd3_21 = value_310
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

_linked_fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973 = False
def fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973(state, local_t2p_l7784_46d72c7400_0, local_t2p_l7785_9199fbdfd5_1):
    "Generated function: fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973"
    global _linked_fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973 = True
    with state._heap.frame(state, (local_t2p_l7784_46d72c7400_0, local_t2p_l7785_9199fbdfd5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7784_46d72c7400_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l7784_46d72c7400_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_receiverText_32943____3bcc1a63a3(state, value_8)
                        value_10 = "RegExp.prototype.flags getter called on non-object " + value_9
                        value_11 = value_10 + ""
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = [_Cell(item) for item in ("hasIndices", "global", "ignoreCase", "multiline", "dotAll", "unicode",)]
                        value_15 = _Vector(value_14, 6)
                        local_t2p_l7786_6e2e33abf2_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l7786_6e2e33abf2_15)
                    value_18 = value_17
                local_t2p_l7787_08cba06262_18 = value_18
                _roots.scopes[-1].append(local_t2p_l7787_08cba06262_18)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7788_0cca4227a8_19 = "dgimsu"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7789_06a610845f_20 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l7788_0cca4227a8_19
                        value_23 = value_22.encode('utf-16-le')
                        def value_24(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_25 = value_24(value_23)
                        local_t2p_l7790_25656b16f5_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l7790_25656b16f5_25)
                    value_28 = value_27
                local_t2p_l7791_1df1d92810_28 = value_28
                _roots.scopes[-1].append(local_t2p_l7791_1df1d92810_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7792_e525df38a4_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l7792_e525df38a4_29
                            value_32 = local_t2p_l7787_08cba06262_18
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l7784_46d72c7400_0.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l7787_08cba06262_18
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l7792_e525df38a4_29
                                value_45 = value_44
                                if math.isnan(value_45):
                                    value_45 = 0
                                elif math.isinf(value_45):
                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                else:
                                    value_45 = int(value_45)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_47 = value_43.cells[value_46].get()
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_50)
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l7789_06a610845f_20
                                        value_53 = local_t2p_l7791_1df1d92810_28
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l7792_e525df38a4_29
                                        value_56 = value_55
                                        if math.isnan(value_56):
                                            value_56 = 0
                                        elif math.isinf(value_56):
                                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                        else:
                                            value_56 = int(value_56)
                                        value_57 = int(value_56) & ((1 << 64) - 1)
                                        value_58 = local_t2p_l7792_e525df38a4_29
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
                                        local_t2p_l7789_06a610845f_20 = value_67
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_68 = local_t2p_l7792_e525df38a4_29
                                value_69 = value_68 + 1.0
                                local_t2p_l7792_e525df38a4_29 = value_69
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
                value_70 = local_t2p_l7784_46d72c7400_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("sticky")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_75)
                local_t2p_l7793_18b3b611ac_76 = value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l7784_46d72c7400_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("unicodeSets")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_83)
                local_t2p_l7794_2a43919b64_84 = value_84
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l7794_2a43919b64_84
                if value_86:
                    try:
                        value_87 = local_t2p_l7789_06a610845f_20
                        value_88 = value_87 + "v"
                        local_t2p_l7789_06a610845f_20 = value_88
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
                value_89 = local_t2p_l7793_18b3b611ac_76
                if value_89:
                    try:
                        value_90 = local_t2p_l7789_06a610845f_20
                        value_91 = value_90 + "y"
                        local_t2p_l7789_06a610845f_20 = value_91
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
                value_92 = local_t2p_l7789_06a610845f_20
                value_93 = value_92
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_93,))
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50 = False
def fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da(state)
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
