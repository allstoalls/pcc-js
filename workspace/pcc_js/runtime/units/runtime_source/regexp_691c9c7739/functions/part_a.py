# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4 = False
def fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1):
    "Generated function: fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4"
    global _linked_fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4, unit_74a9ef478e7d, unit_8464c6923070, unit_881de94e997a, unit_ac73ed8aef22, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4 = True
    with state._heap.frame(state, (local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l182_cadb927072_1.get()
                if value_3:
                    value_4 = "Invalid property name in character class"
                else:
                    value_4 = "Invalid property name"
                local_t2p_l183_c8ce4b4dfb_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l181_d33c509333_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_7)
                value_9 = value_8 == 80.0
                local_t2p_l184_b59a86a168_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l181_d33c509333_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l181_d33c509333_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = value_18 + 1.0
                if value_11 is not None:
                    raise value_11
                value_12._cell(1).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l181_d33c509333_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(123.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_21, value_22)
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l181_d33c509333_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l183_c8ce4b4dfb_4
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_26, value_28)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l181_d33c509333_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                local_t2p_l185_cf50a3ed13_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = -(1.0)
                local_t2p_l186_9ff616a9ae_34 = value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_36 = local_t2p_l181_d33c509333_0.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        value_39 = local_t2p_l181_d33c509333_0.get()
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        value_43 = len(value_42.cells)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = value_38 < value_45
                        value_47 = value_46
                        if value_46:
                            value_48 = local_t2p_l181_d33c509333_0.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = local_t2p_l181_d33c509333_0.get()
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                            value_55 = value_54
                            if math.isnan(value_55):
                                value_55 = 0
                            elif math.isinf(value_55):
                                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                            else:
                                value_55 = int(value_55)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            if value_56 < 0 or value_56 >= len(value_51.cells):
                                raise PortableFault(1, None)
                            value_57 = value_51.cells[value_56].get()
                            value_58 = value_57 != 125.0
                            value_47 = value_58
                        value_59 = value_47
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_59:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l181_d33c509333_0.get()
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                            _stmt_stack[-1].append(value_62)
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l181_d33c509333_0.get()
                            _stmt_stack[-1].append(value_64)
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                            value_67 = value_66
                            if math.isnan(value_67):
                                value_67 = 0
                            elif math.isinf(value_67):
                                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                            else:
                                value_67 = int(value_67)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            if value_68 < 0 or value_68 >= len(value_63.cells):
                                raise PortableFault(1, None)
                            value_69 = value_63.cells[value_68].get()
                            value_70 = value_69 == 61.0
                            value_71 = value_70
                            if value_70:
                                value_72 = local_t2p_l186_9ff616a9ae_34
                                value_73 = value_72 < 0.0
                                value_71 = value_73
                            if value_71:
                                try:
                                    value_74 = local_t2p_l181_d33c509333_0.get()
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                                    local_t2p_l186_9ff616a9ae_34 = value_76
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
                            value_77 = None
                            try:
                                value_79 = local_t2p_l181_d33c509333_0.get()
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                value_78 = value_80
                            except PortableFault as value_81:
                                value_77 = value_81
                                value_78 = None
                            value_82 = local_t2p_l181_d33c509333_0.get()
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                            value_85 = value_84 + 1.0
                            if value_77 is not None:
                                raise value_77
                            value_78._cell(1).value = value_85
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
                value_86 = local_t2p_l181_d33c509333_0.get()
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                local_t2p_l187_a8ac76b31e_88 = value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l181_d33c509333_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(125.0)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_91, value_92)
                value_94 = not (value_93)
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l181_d33c509333_0.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l183_c8ce4b4dfb_4
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_96, value_98)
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
                with _roots.heap.scope_context:
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l188_42f5e9db0d_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l188_42f5e9db0d_100)
                    value_103 = value_102
                local_t2p_l189_8a5c294126_103 = _roots.bind(_Cell(value_103))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l186_9ff616a9ae_34
                value_106 = value_105 < 0.0
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l181_d33c509333_0.get()
                        _stmt_stack[-1].append(value_107)
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                        _stmt_stack[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l185_cf50a3ed13_32
                        value_112 = value_111
                        if math.isnan(value_112):
                            value_112 = 0
                        elif math.isinf(value_112):
                            value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                        else:
                            value_112 = int(value_112)
                        value_113 = int(value_112) & ((1 << 64) - 1)
                        value_114 = local_t2p_l187_a8ac76b31e_88
                        value_115 = value_114
                        if math.isnan(value_115):
                            value_115 = 0
                        elif math.isinf(value_115):
                            value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                        else:
                            value_115 = int(value_115)
                        value_116 = int(value_115) & ((1 << 64) - 1)
                        if value_113 < 0 or value_116 < value_113 or value_116 > len(value_110.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_117 = _roots.keep(bytearray())
                        for value_118 in range(value_113, value_116):
                            value_119 = _roots.keep(value_110.cells[value_118].get())
                            if not (0 <= value_119 <= 65535) or int(value_119) != value_119:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_120 = int(value_119)
                            value_117.append(value_120 & 255)
                            value_117.append(value_120 >> 8)
                        try:
                            value_121 = value_117.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        local_t2p_l190_f685e4f0ec_121 = value_121
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l190_f685e4f0ec_121
                        value_124 = "gc=" + value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_8464c6923070.fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l189_8a5c294126_103.value = value_126
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l189_8a5c294126_103.get()
                        _stmt_stack[-1].append(value_127)
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = len(value_128.cells)
                        value_130 = int(value_129) & ((1 << 64) - 1)
                        value_131 = float(value_130)
                        value_132 = value_131 == 0.0
                        if value_132:
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l190_f685e4f0ec_121
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_8464c6923070.fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a(state, value_134)
                                _stmt_stack[-1].append(value_135)
                                local_t2p_l189_8a5c294126_103.value = value_135
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l181_d33c509333_0.get()
                        _stmt_stack[-1].append(value_136)
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                        _stmt_stack[-1].append(value_138)
                        if value_138 is None:
                            raise PortableFault(1, None)
                        value_139 = value_138.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l185_cf50a3ed13_32
                        value_141 = value_140
                        if math.isnan(value_141):
                            value_141 = 0
                        elif math.isinf(value_141):
                            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
                        else:
                            value_141 = int(value_141)
                        value_142 = int(value_141) & ((1 << 64) - 1)
                        value_143 = local_t2p_l186_9ff616a9ae_34
                        value_144 = value_143
                        if math.isnan(value_144):
                            value_144 = 0
                        elif math.isinf(value_144):
                            value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                        else:
                            value_144 = int(value_144)
                        value_145 = int(value_144) & ((1 << 64) - 1)
                        if value_142 < 0 or value_145 < value_142 or value_145 > len(value_139.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_146 = _roots.keep(bytearray())
                        for value_147 in range(value_142, value_145):
                            value_148 = _roots.keep(value_139.cells[value_147].get())
                            if not (0 <= value_148 <= 65535) or int(value_148) != value_148:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_149 = int(value_148)
                            value_146.append(value_149 & 255)
                            value_146.append(value_149 >> 8)
                        try:
                            value_150 = value_146.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        local_t2p_l191_cb775d94fb_150 = value_150
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l191_cb775d94fb_150
                        value_153 = value_152 == "Script"
                        value_154 = value_153
                        if not value_153:
                            value_155 = local_t2p_l191_cb775d94fb_150
                            value_156 = value_155 == "sc"
                            value_154 = value_156
                        value_157 = value_154
                        if not value_154:
                            value_158 = local_t2p_l191_cb775d94fb_150
                            value_159 = value_158 == "Script_Extensions"
                            value_157 = value_159
                        value_160 = value_157
                        if not value_157:
                            value_161 = local_t2p_l191_cb775d94fb_150
                            value_162 = value_161 == "scx"
                            value_160 = value_162
                        if value_160:
                            _stmt_stack.append([])
                            try:
                                value_163 = local_t2p_l191_cb775d94fb_150
                                value_164 = value_163 == "Script"
                                value_165 = value_164
                                if not value_164:
                                    value_166 = local_t2p_l191_cb775d94fb_150
                                    value_167 = value_166 == "sc"
                                    value_165 = value_167
                                if value_165:
                                    value_168 = "sc="
                                else:
                                    value_168 = "scx="
                                local_t2p_l192_b4c235048b_168 = value_168
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l192_b4c235048b_168
                                value_171 = local_t2p_l181_d33c509333_0.get()
                                _stmt_stack[-1].append(value_171)
                                if value_171 is None:
                                    raise PortableFault(1, None)
                                value_172 = value_171.get()
                                _stmt_stack[-1].append(value_172)
                                value_173 = (value_172._fields[0].get() if value_172._addressed & (1 << 0) else value_172._fields[0])
                                _stmt_stack[-1].append(value_173)
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l186_9ff616a9ae_34
                                value_176 = value_175 + 1.0
                                value_177 = value_176
                                if math.isnan(value_177):
                                    value_177 = 0
                                elif math.isinf(value_177):
                                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                                else:
                                    value_177 = int(value_177)
                                value_178 = int(value_177) & ((1 << 64) - 1)
                                value_179 = local_t2p_l187_a8ac76b31e_88
                                value_180 = value_179
                                if math.isnan(value_180):
                                    value_180 = 0
                                elif math.isinf(value_180):
                                    value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                else:
                                    value_180 = int(value_180)
                                value_181 = int(value_180) & ((1 << 64) - 1)
                                if value_178 < 0 or value_181 < value_178 or value_181 > len(value_174.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_182 = _roots.keep(bytearray())
                                for value_183 in range(value_178, value_181):
                                    value_184 = _roots.keep(value_174.cells[value_183].get())
                                    if not (0 <= value_184 <= 65535) or int(value_184) != value_184:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_185 = int(value_184)
                                    value_182.append(value_185 & 255)
                                    value_182.append(value_185 >> 8)
                                try:
                                    value_186 = value_182.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_187 = value_170 + value_186
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_8464c6923070.fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a(state, value_188)
                                _stmt_stack[-1].append(value_189)
                                local_t2p_l189_8a5c294126_103.value = value_189
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_190 = local_t2p_l191_cb775d94fb_150
                        value_191 = value_190 == "General_Category"
                        value_192 = value_191
                        if not value_191:
                            value_193 = local_t2p_l191_cb775d94fb_150
                            value_194 = value_193 == "gc"
                            value_192 = value_194
                        if value_192:
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l181_d33c509333_0.get()
                                _stmt_stack[-1].append(value_195)
                                if value_195 is None:
                                    raise PortableFault(1, None)
                                value_196 = value_195.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                                _stmt_stack[-1].append(value_197)
                                if value_197 is None:
                                    raise PortableFault(1, None)
                                value_198 = value_197.get()
                                _stmt_stack[-1].append(value_198)
                                value_199 = local_t2p_l186_9ff616a9ae_34
                                value_200 = value_199 + 1.0
                                value_201 = value_200
                                if math.isnan(value_201):
                                    value_201 = 0
                                elif math.isinf(value_201):
                                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                else:
                                    value_201 = int(value_201)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                value_203 = local_t2p_l187_a8ac76b31e_88
                                value_204 = value_203
                                if math.isnan(value_204):
                                    value_204 = 0
                                elif math.isinf(value_204):
                                    value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                else:
                                    value_204 = int(value_204)
                                value_205 = int(value_204) & ((1 << 64) - 1)
                                if value_202 < 0 or value_205 < value_202 or value_205 > len(value_198.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_206 = _roots.keep(bytearray())
                                for value_207 in range(value_202, value_205):
                                    value_208 = _roots.keep(value_198.cells[value_207].get())
                                    if not (0 <= value_208 <= 65535) or int(value_208) != value_208:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_209 = int(value_208)
                                    value_206.append(value_209 & 255)
                                    value_206.append(value_209 >> 8)
                                try:
                                    value_210 = value_206.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_211 = "gc=" + value_210
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = unit_8464c6923070.fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a(state, value_212)
                                _stmt_stack[-1].append(value_213)
                                local_t2p_l189_8a5c294126_103.value = value_213
                            except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_214 = local_t2p_l189_8a5c294126_103.get()
                _stmt_stack[-1].append(value_214)
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214.get()
                _stmt_stack[-1].append(value_215)
                value_216 = len(value_215.cells)
                value_217 = int(value_216) & ((1 << 64) - 1)
                value_218 = float(value_217)
                value_219 = value_218 == 0.0
                if value_219:
                    _stmt_stack.append([])
                    try:
                        value_220 = local_t2p_l181_d33c509333_0.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l183_c8ce4b4dfb_4
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_221, value_223)
                        _stmt_stack[-1].append(value_224)
                        _roots.operands[0].append(value_224)
                        return value_224
                    except (_Return, _Thrown) as _stmt_error:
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
                value_225 = local_t2p_l181_d33c509333_0.get()
                _stmt_stack[-1].append(value_225)
                if value_225 is None:
                    raise PortableFault(1, None)
                value_226 = value_225.get()
                _stmt_stack[-1].append(value_226)
                value_227 = (value_226._fields[4].get() if value_226._addressed & (1 << 4) else value_226._fields[4])
                if value_227:
                    _stmt_stack.append([])
                    try:
                        value_228 = _Cell("t2p: a Unicode property escape under the i flag needs the complete case folding table")
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_228)
                        _stmt_stack[-1].append(value_229)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_230 = _Vector([], 0)
                                local_t2p_l193_447a231ebb_230 = _roots.bind(_Cell(value_230))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_232 = _roots.keep(local_t2p_l193_447a231ebb_230)
                            value_233 = value_232
                        _roots.operands[0].append(value_233)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_234 = local_t2p_l184_b59a86a168_9
                if value_234:
                    value_236 = local_t2p_l189_8a5c294126_103.get()
                    _stmt_stack[-1].append(value_236)
                    value_237 = _Cell(value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = _Cell(1114111.0)
                    _stmt_stack[-1].append(value_238)
                    value_239 = unit_8464c6923070.fn_t2p_rt_regexp_ts_complement_21195____2cd48b9a1b(state, value_237, value_238)
                    _stmt_stack[-1].append(value_239)
                    value_235 = value_239
                else:
                    value_240 = local_t2p_l189_8a5c294126_103.get()
                    _stmt_stack[-1].append(value_240)
                    value_235 = value_240
                _roots.operands[0].append(value_235)
                return value_235
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1 = False
def fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1(state, local_t2p_l248_babe08786a_0):
    "Generated function: fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1"
    global _linked_fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1, unit_4f482208d373, unit_4fb770ef35bb, unit_74a9ef478e7d, unit_881de94e997a, unit_9770eb13ba5c, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1 = True
    with state._heap.frame(state, (local_t2p_l248_babe08786a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l248_babe08786a_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l248_babe08786a_0.get()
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
                value_11 = local_t2p_l248_babe08786a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(94.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_12, value_13)
                local_t2p_l249_fdaedc4341_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l250_56655f14ae_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l250_56655f14ae_16)
                    value_19 = value_18
                local_t2p_l251_ee109d0e5e_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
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
                                    value_22 = local_t2p_l248_babe08786a_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_23)
                                    value_25 = value_24 < 0.0
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l249_fdaedc4341_14
                                            _stmt_stack.append([])
                                            try:
                                                value_27 = local_t2p_l248_babe08786a_0.get()
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell(value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = _Cell("Unterminated character class")
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_28, value_29)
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
                                    value_31 = local_t2p_l248_babe08786a_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(93.0)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_32, value_33)
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l249_fdaedc4341_14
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
                                            local_t2p_l252_8ef0626be3_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_38 = _roots.keep(local_t2p_l252_8ef0626be3_36)
                                        value_39 = value_38
                                    local_t2p_l253_976a7ba71d_39 = _roots.bind(_Cell(value_39))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l248_babe08786a_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l253_976a7ba71d_39.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c(state, value_42, value_44)
                                    local_t2p_l254_9eb1c5a67d_45 = value_45
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l248_babe08786a_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_48)
                                    value_50 = value_49 == 45.0
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l248_babe08786a_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_53, value_54)
                                        value_56 = value_55 != 93.0
                                        value_51 = value_56
                                    value_57 = value_51
                                    if value_51:
                                        value_58 = local_t2p_l248_babe08786a_0.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_59, value_60)
                                        value_62 = value_61 >= 0.0
                                        value_57 = value_62
                                    if value_57:
                                        def value_63():
                                            nonlocal local_t2p_l249_fdaedc4341_14, local_t2p_l254_9eb1c5a67d_45
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_64 = None
                                                    try:
                                                        value_66 = local_t2p_l248_babe08786a_0.get()
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        value_65 = value_67
                                                    except PortableFault as value_68:
                                                        value_64 = value_68
                                                        value_65 = None
                                                    value_69 = local_t2p_l248_babe08786a_0.get()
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
                                                            local_t2p_l255_f3b5395029_73 = _roots.bind(_Cell(value_73))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_75 = _roots.keep(local_t2p_l255_f3b5395029_73)
                                                        value_76 = value_75
                                                    local_t2p_l256_f6bd75e590_76 = value_76
                                                    _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_76)
                                                _stmt_stack.append([])
                                                try:
                                                    value_78 = local_t2p_l248_babe08786a_0.get()
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = local_t2p_l256_f6bd75e590_76
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c(state, value_79, value_81)
                                                    local_t2p_l257_5f50f1db47_82 = value_82
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_84 = local_t2p_l254_9eb1c5a67d_45
                                                    value_85 = value_84
                                                    if value_84:
                                                        value_86 = local_t2p_l257_5f50f1db47_82
                                                        value_85 = value_86
                                                    if value_85:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l253_976a7ba71d_39.get()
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
                                                            value_92 = local_t2p_l256_f6bd75e590_76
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
                                                                    value_98 = local_t2p_l248_babe08786a_0.get()
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = _Cell("Range out of order in character class")
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_99, value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    _roots.operands[0].append(value_101)
                                                                    return (value_101,)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l251_ee109d0e5e_19.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = local_t2p_l253_976a7ba71d_39.get()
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
                                                            value_111 = local_t2p_l251_ee109d0e5e_19.get()
                                                            _stmt_stack[-1].append(value_111)
                                                            if value_111 is None:
                                                                raise PortableFault(1, None)
                                                            value_112 = value_111.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = local_t2p_l256_f6bd75e590_76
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
                                                            value_120 = local_t2p_l248_babe08786a_0.get()
                                                            _stmt_stack[-1].append(value_120)
                                                            if value_120 is None:
                                                                raise PortableFault(1, None)
                                                            value_121 = value_120.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                                                            if value_122:
                                                                with _roots.heap.statement_context:
                                                                    value_123 = local_t2p_l248_babe08786a_0.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _Cell(value_123)
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = _Cell("Invalid character class")
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_124, value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    _roots.operands[0].append(value_126)
                                                                    return (value_126,)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_127 = local_t2p_l251_ee109d0e5e_19.get()
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = _Cell(value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = local_t2p_l253_976a7ba71d_39.get()
                                                                    _stmt_stack[-1].append(value_129)
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_128, value_130)
                                                                with _roots.heap.statement_context:
                                                                    value_132 = local_t2p_l251_ee109d0e5e_19.get()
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
                                                                    value_136 = local_t2p_l251_ee109d0e5e_19.get()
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
                                                                    value_140 = local_t2p_l251_ee109d0e5e_19.get()
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = _Cell(value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = local_t2p_l256_f6bd75e590_76
                                                                    value_143 = _Cell(value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_141, value_143)
                                        _forwarded = value_63()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_145():
                                            nonlocal local_t2p_l249_fdaedc4341_14, local_t2p_l254_9eb1c5a67d_45
                                            _stmt_stack.append([])
                                            try:
                                                value_146 = local_t2p_l251_ee109d0e5e_19.get()
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = _Cell(value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = local_t2p_l253_976a7ba71d_39.get()
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell(value_148)
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_147, value_149)
                                            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l248_babe08786a_0.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l251_ee109d0e5e_19.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60(state, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l249_fdaedc4341_14
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, value_152, value_156, value_158)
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

_linked_fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43 = False
def fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43(state, local_t2p_l394_ee865972b1_0):
    "Generated function: fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43"
    global _linked_fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43, unit_232313f05355
    if not _linked_fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43 = True
    with state._heap.frame(state, (local_t2p_l394_ee865972b1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l394_ee865972b1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l394_ee865972b1_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l395_a63f6b0a08_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l395_a63f6b0a08_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 22
                            if value_13:
                                try:
                                    value_14 = local_t2p_l395_a63f6b0a08_9
                                    if value_14.tag != 22:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.cells[0].get()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("RegExp.prototype.source getter called on non-RegExp object")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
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

_linked_fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9 = False
def fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9(state, local_t2p_l446_a340583acc_0, local_t2p_l447_55e12650b7_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9"
    global _linked_fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9 = True
    with state._heap.frame(state, (local_t2p_l446_a340583acc_0, local_t2p_l447_55e12650b7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l446_a340583acc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l447_55e12650b7_1.get()
                value_6 = value_5
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0(state, value_4, value_8)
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

_linked_fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0 = False
def fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0(state, local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1):
    "Generated function: fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0"
    global _linked_fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0, unit_3d0c4d3b503e, unit_4f482208d373, unit_d79bc5f7d0bd, unit_efc399a19347, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0 = True
    with state._heap.frame(state, (local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l449_a4336b834a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l450_ac16e4845a_5 = value_5
                _roots.scopes[-1].append(local_t2p_l450_ac16e4845a_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l448_5962b1b3fa_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l450_ac16e4845a_5
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_efc399a19347.fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l451_be64301109_11 = value_11
                _roots.scopes[-1].append(local_t2p_l451_be64301109_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l451_be64301109_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_17 == 0.0
                if value_18:
                    try:
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_19)
                        return value_19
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
                value_20 = local_t2p_l448_5962b1b3fa_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("exec")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4f482208d373.fn_t2p_rt_regexp_ts_programOf_44255____61de9bb3cc(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l450_ac16e4845a_5
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l449_a4336b834a_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l451_be64301109_11
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_matchArray_49077____f9cae3eeaa(state, value_24, value_26, value_28, value_30)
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

_linked_fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75 = False
def fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75"
    global _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75, unit_4f482208d373, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75 = True
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("exec")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4f482208d373.fn_t2p_rt_regexp_ts_programOf_44255____61de9bb3cc(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l471_c83676c4ec_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_regexp_ts_execString_48841____4481dae5c0(state, value_8, value_15)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e = False
def fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e, unit_5a6dc32cde16, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("exec")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(1.0)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_regExpExecMethod_50617__508b10af75), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                state.global_t2p_rt_regexp_ts_builtinExec_50486____71d01df8b7.value = value_6
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914 = False
def fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914 = True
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
                value_3 = _Cell("unicode")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get unicode")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("u")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8464c6923070.fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a = False
def fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a, unit_51fda80c043a, unit_5a6dc32cde16, unit_881de94e997a, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68175____7cf28b717a = True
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
                value_3 = _Cell("match")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.match]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4 = False
def fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da = False
def fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3(state)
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
