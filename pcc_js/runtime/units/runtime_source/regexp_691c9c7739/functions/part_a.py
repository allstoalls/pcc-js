# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663 = False
def fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663(state, local_t2p_l7418_76129464d7_0):
    "Generated function: fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663"
    global _linked_fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663, unit_4f482208d373, unit_4fb770ef35bb, unit_8464c6923070, unit_881de94e997a, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663 = True
    with state._heap.frame(state, (local_t2p_l7418_76129464d7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l7418_76129464d7_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l7418_76129464d7_0.get()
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
                value_11 = local_t2p_l7418_76129464d7_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_4f482208d373.fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l7419_6b7430a388_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7419_6b7430a388_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7419_6b7430a388_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 > 0.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l7419_6b7430a388_13
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_881de94e997a.fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244(state, value_22, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l7418_76129464d7_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_28)
                local_t2p_l7420_ace4a7eed5_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l7420_ace4a7eed5_29
                value_32 = value_31 >= 49.0
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l7420_ace4a7eed5_29
                    value_35 = value_34 <= 57.0
                    value_33 = value_35
                if value_33:
                    try:
                        value_36 = local_t2p_l7418_76129464d7_0.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        local_t2p_l7421_fdc8d6c993_38 = value_38
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_8464c6923070.fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8(state, value_41)
                        local_t2p_l7422_dcc7cfabf7_42 = value_42
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l7422_dcc7cfabf7_42
                        value_45 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[7].get() if value_46._addressed & (1 << 7) else value_46._fields[7])
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = len(value_48.cells)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        value_51 = float(value_50)
                        value_52 = value_44 < value_51
                        if value_52:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l7418_76129464d7_0.get()
                                        _stmt_stack[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                                        if value_55:
                                            value_56 = 18.0
                                        else:
                                            value_56 = 10.0
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l7422_dcc7cfabf7_42
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _roots.keep(_Vector([value_57, value_59], 2))
                                        local_t2p_l7423_c61bc54d61_60 = _roots.bind(_Cell(value_60))
                                    value_62 = _roots.keep(local_t2p_l7423_c61bc54d61_60)
                                    value_63 = value_62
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
                        value_64 = None
                        try:
                            value_66 = local_t2p_l7418_76129464d7_0.get()
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_65 = value_67
                        except PortableFault as value_68:
                            value_64 = value_68
                            value_65 = None
                        value_69 = local_t2p_l7421_fdc8d6c993_38
                        if value_64 is not None:
                            raise value_64
                        value_65._cell(1).value = value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                        if value_72:
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l7418_76129464d7_0.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_74, value_75)
                                _stmt_stack[-1].append(value_76)
                                _roots.operands[0].append(value_76)
                                return value_76
                            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l7420_ace4a7eed5_29
                value_78 = value_77 == 107.0
                value_79 = value_78
                if value_78:
                    value_80 = local_t2p_l7418_76129464d7_0.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_hasNames_19697____07844ffe9f(state, value_81)
                    value_79 = value_82
                if value_79:
                    try:
                        value_83 = None
                        try:
                            value_85 = local_t2p_l7418_76129464d7_0.get()
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_84 = value_86
                        except PortableFault as value_87:
                            value_83 = value_87
                            value_84 = None
                        value_88 = local_t2p_l7418_76129464d7_0.get()
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                        value_91 = value_90 + 1.0
                        if value_83 is not None:
                            raise value_83
                        value_84._cell(1).value = value_91
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(60.0)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_93, value_94)
                        value_96 = not (value_95)
                        if value_96:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l7418_76129464d7_0.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("Invalid named reference")
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_98, value_99)
                                _stmt_stack[-1].append(value_100)
                                _roots.operands[0].append(value_100)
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
                        value_101 = local_t2p_l7418_76129464d7_0.get()
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                        local_t2p_l7424_d7ee11a0b2_103 = value_103
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_105 = local_t2p_l7418_76129464d7_0.get()
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                value_108 = local_t2p_l7418_76129464d7_0.get()
                                if value_108 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_108.get()
                                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                value_112 = len(value_111.cells)
                                value_113 = int(value_112) & ((1 << 64) - 1)
                                value_114 = float(value_113)
                                value_115 = value_107 < value_114
                                value_116 = value_115
                                if value_115:
                                    value_117 = local_t2p_l7418_76129464d7_0.get()
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = local_t2p_l7418_76129464d7_0.get()
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = (value_122._fields[1].get() if value_122._addressed & (1 << 1) else value_122._fields[1])
                                    value_124 = value_123
                                    if math.isnan(value_124):
                                        value_124 = 0
                                    elif math.isinf(value_124):
                                        value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                    else:
                                        value_124 = int(value_124)
                                    value_125 = int(value_124) & ((1 << 64) - 1)
                                    if value_125 < 0 or value_125 >= len(value_120.cells):
                                        raise PortableFault(1, None)
                                    value_126 = value_120.cells[value_125].get()
                                    value_127 = value_126 != 62.0
                                    value_116 = value_127
                                value_128 = value_116
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_128:
                                break
                            try:
                                try:
                                    value_129 = None
                                    try:
                                        value_131 = local_t2p_l7418_76129464d7_0.get()
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        value_130 = value_132
                                    except PortableFault as value_133:
                                        value_129 = value_133
                                        value_130 = None
                                    value_134 = local_t2p_l7418_76129464d7_0.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_136 = (value_135._fields[1].get() if value_135._addressed & (1 << 1) else value_135._fields[1])
                                    value_137 = value_136 + 1.0
                                    if value_129 is not None:
                                        raise value_129
                                    value_130._cell(1).value = value_137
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
                        value_138 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l7424_d7ee11a0b2_103
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78(state, value_139, value_141, value_145)
                        local_t2p_l7425_2758334377_146 = value_146
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(62.0)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_149, value_150)
                        value_152 = not (value_151)
                        if value_152:
                            _stmt_stack.append([])
                            try:
                                value_153 = local_t2p_l7418_76129464d7_0.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell("Invalid named reference")
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_154, value_155)
                                _stmt_stack[-1].append(value_156)
                                _roots.operands[0].append(value_156)
                                return value_156
                            except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l7426_34a9f8e9c7_156 = 1.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_158 = local_t2p_l7426_34a9f8e9c7_156
                                    value_159 = local_t2p_l7418_76129464d7_0.get()
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    value_161 = (value_160._fields[7].get() if value_160._addressed & (1 << 7) else value_160._fields[7])
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161.get()
                                    value_163 = len(value_162.cells)
                                    value_164 = int(value_163) & ((1 << 64) - 1)
                                    value_165 = float(value_164)
                                    value_166 = value_158 < value_165
                                    value_167 = value_166
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_167:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_168 = local_t2p_l7418_76129464d7_0.get()
                                        _stmt_stack[-1].append(value_168)
                                        if value_168 is None:
                                            raise PortableFault(1, None)
                                        value_169 = value_168.get()
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = (value_169._fields[7].get() if value_169._addressed & (1 << 7) else value_169._fields[7])
                                        _stmt_stack[-1].append(value_170)
                                        if value_170 is None:
                                            raise PortableFault(1, None)
                                        value_171 = value_170.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = local_t2p_l7426_34a9f8e9c7_156
                                        value_173 = value_172
                                        if math.isnan(value_173):
                                            value_173 = 0
                                        elif math.isinf(value_173):
                                            value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                        else:
                                            value_173 = int(value_173)
                                        value_174 = int(value_173) & ((1 << 64) - 1)
                                        if value_174 < 0 or value_174 >= len(value_171.cells):
                                            raise PortableFault(1, None)
                                        value_175 = value_171.cells[value_174].get()
                                        value_176 = local_t2p_l7425_2758334377_146
                                        value_177 = value_175 == value_176
                                        if value_177:
                                            def value_178():
                                                nonlocal local_t2p_l7420_ace4a7eed5_29, local_t2p_l7424_d7ee11a0b2_103, local_t2p_l7425_2758334377_146, local_t2p_l7426_34a9f8e9c7_156
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_179 = local_t2p_l7418_76129464d7_0.get()
                                                            _stmt_stack[-1].append(value_179)
                                                            if value_179 is None:
                                                                raise PortableFault(1, None)
                                                            value_180 = value_179.get()
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = (value_180._fields[3].get() if value_180._addressed & (1 << 3) else value_180._fields[3])
                                                            if value_181:
                                                                value_182 = 18.0
                                                            else:
                                                                value_182 = 10.0
                                                            value_183 = _Cell(value_182)
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = local_t2p_l7426_34a9f8e9c7_156
                                                            value_185 = _Cell(value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = _roots.keep(_Vector([value_183, value_185], 2))
                                                            local_t2p_l7427_bc79fff55b_186 = _roots.bind(_Cell(value_186))
                                                        value_188 = _roots.keep(local_t2p_l7427_bc79fff55b_186)
                                                        value_189 = value_188
                                                    _roots.operands[0].append(value_189)
                                                    return (value_189,)
                                            _forwarded = value_178()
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
                                        value_190 = local_t2p_l7426_34a9f8e9c7_156
                                        value_191 = value_190 + 1.0
                                        local_t2p_l7426_34a9f8e9c7_156 = value_191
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
                        value_192 = local_t2p_l7418_76129464d7_0.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell("Invalid named capture referenced")
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_193, value_194)
                        _stmt_stack[-1].append(value_195)
                        _roots.operands[0].append(value_195)
                        return value_195
                    except (_Return, _Thrown) as _stmt_error:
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
                value_196 = local_t2p_l7418_76129464d7_0.get()
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = local_t2p_l7418_76129464d7_0.get()
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(False)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_881de94e997a.fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f(state, value_199, value_200)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_literal_13406____a9a5f1c050(state, value_197, value_202)
                _stmt_stack[-1].append(value_203)
                _roots.operands[0].append(value_203)
                return value_203
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015 = False
def fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015(state, local_t2p_l7457_070e103d41_0, local_t2p_l7458_f8ba01c54d_1):
    "Generated function: fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015"
    global _linked_fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015, unit_4d89f1d7a209, unit_5a6dc32cde16, unit_73e301235121, unit_9770eb13ba5c, unit_ac73ed8aef22, unit_ba81cffc06f1, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_e9a86ac3d944, unit_f27a6b9cd6f7, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015 = True
    with state._heap.frame(state, (local_t2p_l7457_070e103d41_0, local_t2p_l7458_f8ba01c54d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7459_97e8b7cce6_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l7459_97e8b7cce6_2
                            value_5 = state.global_t2p_rt_regexp_ts_compiledSources_1873____6759b50e4f.get()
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
                                value_12 = state.global_t2p_rt_regexp_ts_compiledSources_1873____6759b50e4f.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l7459_97e8b7cce6_2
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
                                value_18 = local_t2p_l7457_070e103d41_0.get()
                                value_19 = value_17 == value_18
                                value_20 = value_19
                                if value_19:
                                    value_21 = state.global_t2p_rt_regexp_ts_compiledFlags_1955____201c54b8e9.get()
                                    _stmt_stack[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l7459_97e8b7cce6_2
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
                                    value_27 = local_t2p_l7458_f8ba01c54d_1.get()
                                    value_28 = value_26 == value_27
                                    value_20 = value_28
                                if value_20:
                                    try:
                                        value_29 = state.global_t2p_rt_regexp_ts_compiledPrograms_1910___4748943afe.get()
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = local_t2p_l7459_97e8b7cce6_2
                                        value_32 = value_31
                                        if math.isnan(value_32):
                                            value_32 = 0
                                        elif math.isinf(value_32):
                                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                        else:
                                            value_32 = int(value_32)
                                        value_33 = int(value_32) & ((1 << 64) - 1)
                                        if value_33 < 0 or value_33 >= len(value_30.cells):
                                            raise PortableFault(1, None)
                                        value_34 = value_30.cells[value_33].get()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l7459_97e8b7cce6_2
                                value_36 = value_35 + 1.0
                                local_t2p_l7459_97e8b7cce6_2 = value_36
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
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l7458_f8ba01c54d_1.get()
                        value_38 = value_37.encode('utf-16-le')
                        def value_39(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_40 = value_39(value_38)
                        local_t2p_l7460_2d0dc16a4d_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l7460_2d0dc16a4d_40)
                    value_43 = value_42
                local_t2p_l7461_46f7ee0af7_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7462_1ff55dc852_44 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7463_ac96170ecb_45 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7464_72aa16aa80_46 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7465_6255869751_47 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7466_a5ffe1ba1f_48 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7467_1546ada094_49 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7468_75972f86a6_50 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_52 = local_t2p_l7468_75972f86a6_50
                            value_53 = local_t2p_l7461_46f7ee0af7_43.get()
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_55 = len(value_54.cells)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            value_57 = float(value_56)
                            value_58 = value_52 < value_57
                            value_59 = value_58
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_59:
                            break
                        try:
                            try:
                                value_60 = local_t2p_l7461_46f7ee0af7_43.get()
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                value_62 = local_t2p_l7468_75972f86a6_50
                                value_63 = value_62
                                if math.isnan(value_63):
                                    value_63 = 0
                                elif math.isinf(value_63):
                                    value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                else:
                                    value_63 = int(value_63)
                                value_64 = int(value_63) & ((1 << 64) - 1)
                                if value_64 < 0 or value_64 >= len(value_61.cells):
                                    raise PortableFault(1, None)
                                value_65 = value_61.cells[value_64].get()
                                local_t2p_l7469_e7314b75ab_65 = value_65
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l7470_ed0b1d2409_66 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_68 = local_t2p_l7469_e7314b75ab_65
                                value_69 = value_68 == 103.0
                                if value_69:
                                    try:
                                        value_70 = local_t2p_l7462_1ff55dc852_44
                                        local_t2p_l7470_ed0b1d2409_66 = value_70
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l7462_1ff55dc852_44 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l7469_e7314b75ab_65
                                        value_72 = value_71 == 105.0
                                        if value_72:
                                            def value_73():
                                                nonlocal local_t2p_l7462_1ff55dc852_44, local_t2p_l7463_ac96170ecb_45, local_t2p_l7464_72aa16aa80_46, local_t2p_l7465_6255869751_47, local_t2p_l7466_a5ffe1ba1f_48, local_t2p_l7467_1546ada094_49, local_t2p_l7468_75972f86a6_50, local_t2p_l7469_e7314b75ab_65, local_t2p_l7470_ed0b1d2409_66
                                                try:
                                                    value_74 = local_t2p_l7463_ac96170ecb_45
                                                    local_t2p_l7470_ed0b1d2409_66 = value_74
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l7463_ac96170ecb_45 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_73()
                                        else:
                                            def value_75():
                                                nonlocal local_t2p_l7462_1ff55dc852_44, local_t2p_l7463_ac96170ecb_45, local_t2p_l7464_72aa16aa80_46, local_t2p_l7465_6255869751_47, local_t2p_l7466_a5ffe1ba1f_48, local_t2p_l7467_1546ada094_49, local_t2p_l7468_75972f86a6_50, local_t2p_l7469_e7314b75ab_65, local_t2p_l7470_ed0b1d2409_66
                                                with _roots.heap.statement_context:
                                                    value_76 = local_t2p_l7469_e7314b75ab_65
                                                    value_77 = value_76 == 109.0
                                                    if value_77:
                                                        try:
                                                            value_78 = local_t2p_l7464_72aa16aa80_46
                                                            local_t2p_l7470_ed0b1d2409_66 = value_78
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            local_t2p_l7464_72aa16aa80_46 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_79 = local_t2p_l7469_e7314b75ab_65
                                                            value_80 = value_79 == 115.0
                                                            if value_80:
                                                                try:
                                                                    value_81 = local_t2p_l7465_6255869751_47
                                                                    local_t2p_l7470_ed0b1d2409_66 = value_81
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    local_t2p_l7465_6255869751_47 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_82 = local_t2p_l7469_e7314b75ab_65
                                                                    value_83 = value_82 == 117.0
                                                                    if value_83:
                                                                        try:
                                                                            value_84 = local_t2p_l7466_a5ffe1ba1f_48
                                                                            local_t2p_l7470_ed0b1d2409_66 = value_84
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            local_t2p_l7466_a5ffe1ba1f_48 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_85 = local_t2p_l7469_e7314b75ab_65
                                                                            value_86 = value_85 == 121.0
                                                                            if value_86:
                                                                                try:
                                                                                    value_87 = local_t2p_l7467_1546ada094_49
                                                                                    local_t2p_l7470_ed0b1d2409_66 = value_87
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                try:
                                                                                    local_t2p_l7467_1546ada094_49 = True
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_88 = local_t2p_l7469_e7314b75ab_65
                                                                                    value_89 = value_88 == 100.0
                                                                                    value_90 = value_89
                                                                                    if not value_89:
                                                                                        value_91 = local_t2p_l7469_e7314b75ab_65
                                                                                        value_92 = value_91 == 118.0
                                                                                        value_90 = value_92
                                                                                    if value_90:
                                                                                        def value_93():
                                                                                            nonlocal local_t2p_l7462_1ff55dc852_44, local_t2p_l7463_ac96170ecb_45, local_t2p_l7464_72aa16aa80_46, local_t2p_l7465_6255869751_47, local_t2p_l7466_a5ffe1ba1f_48, local_t2p_l7467_1546ada094_49, local_t2p_l7468_75972f86a6_50, local_t2p_l7469_e7314b75ab_65, local_t2p_l7470_ed0b1d2409_66
                                                                                            with _roots.heap.statement_context:
                                                                                                value_94 = local_t2p_l7461_46f7ee0af7_43.get()
                                                                                                _stmt_stack[-1].append(value_94)
                                                                                                if value_94 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_95 = value_94.get()
                                                                                                _stmt_stack[-1].append(value_95)
                                                                                                value_96 = local_t2p_l7468_75972f86a6_50
                                                                                                value_97 = value_96
                                                                                                if math.isnan(value_97):
                                                                                                    value_97 = 0
                                                                                                elif math.isinf(value_97):
                                                                                                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                                                                else:
                                                                                                    value_97 = int(value_97)
                                                                                                value_98 = int(value_97) & ((1 << 64) - 1)
                                                                                                value_99 = local_t2p_l7468_75972f86a6_50
                                                                                                value_100 = value_99 + 1.0
                                                                                                value_101 = value_100
                                                                                                if math.isnan(value_101):
                                                                                                    value_101 = 0
                                                                                                elif math.isinf(value_101):
                                                                                                    value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                                                                                else:
                                                                                                    value_101 = int(value_101)
                                                                                                value_102 = int(value_101) & ((1 << 64) - 1)
                                                                                                if value_98 < 0 or value_102 < value_98 or value_102 > len(value_95.cells):
                                                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                value_103 = _roots.keep(bytearray())
                                                                                                for value_104 in range(value_98, value_102):
                                                                                                    value_105 = _roots.keep(value_95.cells[value_104].get())
                                                                                                    if not (0 <= value_105 <= 65535) or int(value_105) != value_105:
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_106 = int(value_105)
                                                                                                    value_103.append(value_106 & 255)
                                                                                                    value_103.append(value_106 >> 8)
                                                                                                try:
                                                                                                    value_107 = value_103.decode('utf-16-le')
                                                                                                except UnicodeDecodeError:
                                                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                value_108 = "t2p: the regular expression flag " + value_107
                                                                                                value_109 = value_108 + " is not translated yet"
                                                                                                value_110 = _Cell(value_109)
                                                                                                _stmt_stack[-1].append(value_110)
                                                                                                value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_110)
                                                                                                _stmt_stack[-1].append(value_111)
                                                                                        value_93()
                                                                                    else:
                                                                                        def value_112():
                                                                                            nonlocal local_t2p_l7462_1ff55dc852_44, local_t2p_l7463_ac96170ecb_45, local_t2p_l7464_72aa16aa80_46, local_t2p_l7465_6255869751_47, local_t2p_l7466_a5ffe1ba1f_48, local_t2p_l7467_1546ada094_49, local_t2p_l7468_75972f86a6_50, local_t2p_l7469_e7314b75ab_65, local_t2p_l7470_ed0b1d2409_66
                                                                                            try:
                                                                                                local_t2p_l7470_ed0b1d2409_66 = True
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_112()
                                            value_75()
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l7470_ed0b1d2409_66
                                if value_113:
                                    _stmt_stack.append([])
                                    try:
                                        value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b(state)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell(value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = local_t2p_l7458_f8ba01c54d_1.get()
                                        value_117 = "Invalid flags supplied to RegExp constructor '" + value_116
                                        value_118 = value_117 + "'"
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_115, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_121)
                                        _stmt_stack[-1].append(value_122)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_123 = local_t2p_l7468_75972f86a6_50
                                value_124 = value_123 + 1.0
                                local_t2p_l7468_75972f86a6_50 = value_124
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
                        value_125 = local_t2p_l7457_070e103d41_0.get()
                        value_126 = value_125.encode('utf-16-le')
                        def value_127(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_128 = value_127(value_126)
                        local_t2p_l7471_824f4533f9_128 = _roots.bind(_Cell(value_128))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l7471_824f4533f9_128)
                    value_131 = value_130
                local_t2p_l7472_8f9b81dd03_131 = value_131
                _roots.scopes[-1].append(local_t2p_l7472_8f9b81dd03_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_133 = local_t2p_l7472_8f9b81dd03_131
                        value_134 = local_t2p_l7466_a5ffe1ba1f_48
                        value_135 = local_t2p_l7463_ac96170ecb_45
                        value_136 = local_t2p_l7465_6255869751_47
                        value_137 = local_t2p_l7464_72aa16aa80_46
                        with _roots.heap.scope_context:
                            try:
                                value_138 = _Vector([], 0)
                                local_t2p_l7473_471c6e580f_138 = _roots.bind(_Cell(value_138))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_140 = _roots.keep(local_t2p_l7473_471c6e580f_138)
                            value_141 = value_140
                        value_142 = local_t2p_l7457_070e103d41_0.get()
                        value_143 = local_t2p_l7458_f8ba01c54d_1.get()
                        value_144 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2429____00c36827cb(value_133, 0.0, value_134, value_135, value_136, value_137, 0.0, value_141, 0.0, value_142, value_143, 0.0, 0.0, False))
                        local_t2p_l7474_111806bafb_144 = _roots.bind(_Cell(value_144))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_146 = _roots.keep(local_t2p_l7474_111806bafb_144)
                    value_147 = value_146
                local_t2p_l7475_cd7045d455_147 = _roots.bind(_Cell(value_147))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = None
                try:
                    value_151 = local_t2p_l7475_cd7045d455_147.get()
                    _stmt_stack[-1].append(value_151)
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151.get()
                    _stmt_stack[-1].append(value_152)
                    value_150 = value_152
                except PortableFault as value_153:
                    value_149 = value_153
                    value_150 = None
                value_154 = local_t2p_l7475_cd7045d455_147.get()
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351(state, value_155)
                _stmt_stack[-1].append(value_156)
                if value_149 is not None:
                    raise value_149
                value_150._cell(7).value = value_156
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7476_9d07146617_156 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_158 = local_t2p_l7476_9d07146617_156
                            value_159 = local_t2p_l7475_cd7045d455_147.get()
                            if value_159 is None:
                                raise PortableFault(1, None)
                            value_160 = value_159.get()
                            value_161 = (value_160._fields[7].get() if value_160._addressed & (1 << 7) else value_160._fields[7])
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            value_163 = len(value_162.cells)
                            value_164 = int(value_163) & ((1 << 64) - 1)
                            value_165 = float(value_164)
                            value_166 = value_158 < value_165
                            value_167 = value_166
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_167:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l7477_3bc80ce26a_167 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_169 = local_t2p_l7477_3bc80ce26a_167
                                            value_170 = local_t2p_l7476_9d07146617_156
                                            value_171 = value_169 < value_170
                                            value_172 = value_171
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_172:
                                            break
                                        try:
                                            def value_173():
                                                nonlocal local_t2p_l7462_1ff55dc852_44, local_t2p_l7463_ac96170ecb_45, local_t2p_l7464_72aa16aa80_46, local_t2p_l7465_6255869751_47, local_t2p_l7466_a5ffe1ba1f_48, local_t2p_l7467_1546ada094_49, local_t2p_l7476_9d07146617_156, local_t2p_l7477_3bc80ce26a_167
                                                with _roots.heap.statement_context:
                                                    value_174 = local_t2p_l7475_cd7045d455_147.get()
                                                    _stmt_stack[-1].append(value_174)
                                                    if value_174 is None:
                                                        raise PortableFault(1, None)
                                                    value_175 = value_174.get()
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = (value_175._fields[7].get() if value_175._addressed & (1 << 7) else value_175._fields[7])
                                                    _stmt_stack[-1].append(value_176)
                                                    if value_176 is None:
                                                        raise PortableFault(1, None)
                                                    value_177 = value_176.get()
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = local_t2p_l7476_9d07146617_156
                                                    value_179 = value_178
                                                    if math.isnan(value_179):
                                                        value_179 = 0
                                                    elif math.isinf(value_179):
                                                        value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                                    else:
                                                        value_179 = int(value_179)
                                                    value_180 = int(value_179) & ((1 << 64) - 1)
                                                    if value_180 < 0 or value_180 >= len(value_177.cells):
                                                        raise PortableFault(1, None)
                                                    value_181 = value_177.cells[value_180].get()
                                                    value_182 = value_181 != ""
                                                    value_183 = value_182
                                                    if value_182:
                                                        value_184 = local_t2p_l7475_cd7045d455_147.get()
                                                        _stmt_stack[-1].append(value_184)
                                                        if value_184 is None:
                                                            raise PortableFault(1, None)
                                                        value_185 = value_184.get()
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = (value_185._fields[7].get() if value_185._addressed & (1 << 7) else value_185._fields[7])
                                                        _stmt_stack[-1].append(value_186)
                                                        if value_186 is None:
                                                            raise PortableFault(1, None)
                                                        value_187 = value_186.get()
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = local_t2p_l7476_9d07146617_156
                                                        value_189 = value_188
                                                        if math.isnan(value_189):
                                                            value_189 = 0
                                                        elif math.isinf(value_189):
                                                            value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                                                        else:
                                                            value_189 = int(value_189)
                                                        value_190 = int(value_189) & ((1 << 64) - 1)
                                                        if value_190 < 0 or value_190 >= len(value_187.cells):
                                                            raise PortableFault(1, None)
                                                        value_191 = value_187.cells[value_190].get()
                                                        value_192 = local_t2p_l7475_cd7045d455_147.get()
                                                        _stmt_stack[-1].append(value_192)
                                                        if value_192 is None:
                                                            raise PortableFault(1, None)
                                                        value_193 = value_192.get()
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = (value_193._fields[7].get() if value_193._addressed & (1 << 7) else value_193._fields[7])
                                                        _stmt_stack[-1].append(value_194)
                                                        if value_194 is None:
                                                            raise PortableFault(1, None)
                                                        value_195 = value_194.get()
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = local_t2p_l7477_3bc80ce26a_167
                                                        value_197 = value_196
                                                        if math.isnan(value_197):
                                                            value_197 = 0
                                                        elif math.isinf(value_197):
                                                            value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                                                        else:
                                                            value_197 = int(value_197)
                                                        value_198 = int(value_197) & ((1 << 64) - 1)
                                                        if value_198 < 0 or value_198 >= len(value_195.cells):
                                                            raise PortableFault(1, None)
                                                        value_199 = value_195.cells[value_198].get()
                                                        value_200 = value_191 == value_199
                                                        value_183 = value_200
                                                    if value_183:
                                                        with _roots.heap.statement_context:
                                                            value_201 = local_t2p_l7475_cd7045d455_147.get()
                                                            _stmt_stack[-1].append(value_201)
                                                            value_202 = _Cell(value_201)
                                                            _stmt_stack[-1].append(value_202)
                                                            value_203 = _Cell("Duplicate capture group name")
                                                            _stmt_stack[-1].append(value_203)
                                                            value_204 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_202, value_203)
                                                            _stmt_stack[-1].append(value_204)
                                                    else:
                                                        pass
                                            value_173()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_205():
                                                nonlocal local_t2p_l7462_1ff55dc852_44, local_t2p_l7463_ac96170ecb_45, local_t2p_l7464_72aa16aa80_46, local_t2p_l7465_6255869751_47, local_t2p_l7466_a5ffe1ba1f_48, local_t2p_l7467_1546ada094_49, local_t2p_l7476_9d07146617_156, local_t2p_l7477_3bc80ce26a_167
                                                try:
                                                    value_206 = local_t2p_l7477_3bc80ce26a_167
                                                    value_207 = value_206 + 1.0
                                                    local_t2p_l7477_3bc80ce26a_167 = value_207
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_205()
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
                                value_208 = local_t2p_l7476_9d07146617_156
                                value_209 = value_208 + 1.0
                                local_t2p_l7476_9d07146617_156 = value_209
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
                value_210 = local_t2p_l7475_cd7045d455_147.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f(state, value_211)
                _stmt_stack[-1].append(value_212)
                local_t2p_l7478_180ef6ff50_212 = value_212
                _roots.scopes[-1].append(local_t2p_l7478_180ef6ff50_212)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_214 = local_t2p_l7475_cd7045d455_147.get()
                _stmt_stack[-1].append(value_214)
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214.get()
                _stmt_stack[-1].append(value_215)
                value_216 = (value_215._fields[1].get() if value_215._addressed & (1 << 1) else value_215._fields[1])
                value_217 = local_t2p_l7472_8f9b81dd03_131
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217.get()
                _stmt_stack[-1].append(value_218)
                value_219 = len(value_218.cells)
                value_220 = int(value_219) & ((1 << 64) - 1)
                value_221 = float(value_220)
                value_222 = value_216 < value_221
                if value_222:
                    _stmt_stack.append([])
                    try:
                        value_223 = local_t2p_l7475_cd7045d455_147.get()
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell("Unmatched ')'")
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_224, value_225)
                        _stmt_stack[-1].append(value_226)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_227 = _Cell(6.0)
                        value_228 = _Cell(0.0)
                        value_229 = _Vector([value_227, value_228], 2)
                        local_t2p_l7479_6564d24fbe_229 = _roots.bind(_Cell(value_229))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_231 = _roots.keep(local_t2p_l7479_6564d24fbe_229)
                    value_232 = value_231
                local_t2p_l7480_e4d1d38e92_232 = value_232
                _roots.scopes[-1].append(local_t2p_l7480_e4d1d38e92_232)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_234 = local_t2p_l7480_e4d1d38e92_232
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = local_t2p_l7478_180ef6ff50_212
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_235, value_237)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_239 = local_t2p_l7480_e4d1d38e92_232
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239.get()
                _stmt_stack[-1].append(value_240)
                value_241 = value_240.capacity
                try:
                    value_240.cells.append(_Cell(6.0))
                    value_242 = len(value_240.cells)
                    value_240.capacity = value_241 if value_242 <= value_241 else max(value_242, max(1, value_241 * 2))
                    if value_240.capacity != value_241:
                        value_240.owner = object()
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
                value_243 = local_t2p_l7480_e4d1d38e92_232
                if value_243 is None:
                    raise PortableFault(1, None)
                value_244 = value_243.get()
                _stmt_stack[-1].append(value_244)
                value_245 = value_244.capacity
                try:
                    value_244.cells.append(_Cell(1.0))
                    value_246 = len(value_244.cells)
                    value_244.capacity = value_245 if value_246 <= value_245 else max(value_246, max(1, value_245 * 2))
                    if value_244.capacity != value_245:
                        value_244.owner = object()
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
                value_247 = local_t2p_l7480_e4d1d38e92_232
                if value_247 is None:
                    raise PortableFault(1, None)
                value_248 = value_247.get()
                _stmt_stack[-1].append(value_248)
                value_249 = value_248.capacity
                try:
                    value_248.cells.append(_Cell(0.0))
                    value_250 = len(value_248.cells)
                    value_248.capacity = value_249 if value_250 <= value_249 else max(value_250, max(1, value_249 * 2))
                    if value_248.capacity != value_249:
                        value_248.owner = object()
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
                with _roots.heap.scope_context:
                    try:
                        value_251 = local_t2p_l7480_e4d1d38e92_232
                        value_252 = local_t2p_l7475_cd7045d455_147.get()
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        value_254 = (value_253._fields[6].get() if value_253._addressed & (1 << 6) else value_253._fields[6])
                        value_255 = value_254 + 1.0
                        value_256 = value_255 * 2.0
                        value_257 = local_t2p_l7475_cd7045d455_147.get()
                        if value_257 is None:
                            raise PortableFault(1, None)
                        value_258 = value_257.get()
                        value_259 = (value_258._fields[8].get() if value_258._addressed & (1 << 8) else value_258._fields[8])
                        value_260 = local_t2p_l7466_a5ffe1ba1f_48
                        value_261 = local_t2p_l7463_ac96170ecb_45
                        value_262 = local_t2p_l7475_cd7045d455_147.get()
                        if value_262 is None:
                            raise PortableFault(1, None)
                        value_263 = value_262.get()
                        value_264 = (value_263._fields[7].get() if value_263._addressed & (1 << 7) else value_263._fields[7])
                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67(value_251, value_256, value_259, value_260, value_261, value_264)
                        local_t2p_l7481_2a955ec5ae_265 = _roots.bind(_Cell(value_265))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_267 = _roots.keep(local_t2p_l7481_2a955ec5ae_265)
                    value_268 = value_267
                local_t2p_l7482_7acc9980c1_268 = value_268
                _roots.scopes[-1].append(local_t2p_l7482_7acc9980c1_268)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_270 = state.global_t2p_rt_regexp_ts_compiledSources_1873____6759b50e4f.get()
                _stmt_stack[-1].append(value_270)
                if value_270 is None:
                    raise PortableFault(1, None)
                value_271 = value_270.get()
                _stmt_stack[-1].append(value_271)
                value_272 = local_t2p_l7457_070e103d41_0.get()
                value_273 = value_271.capacity
                try:
                    value_271.cells.append(_Cell(value_272))
                    value_274 = len(value_271.cells)
                    value_271.capacity = value_273 if value_274 <= value_273 else max(value_274, max(1, value_273 * 2))
                    if value_271.capacity != value_273:
                        value_271.owner = object()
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
                value_275 = state.global_t2p_rt_regexp_ts_compiledFlags_1955____201c54b8e9.get()
                _stmt_stack[-1].append(value_275)
                if value_275 is None:
                    raise PortableFault(1, None)
                value_276 = value_275.get()
                _stmt_stack[-1].append(value_276)
                value_277 = local_t2p_l7458_f8ba01c54d_1.get()
                value_278 = value_276.capacity
                try:
                    value_276.cells.append(_Cell(value_277))
                    value_279 = len(value_276.cells)
                    value_276.capacity = value_278 if value_279 <= value_278 else max(value_279, max(1, value_278 * 2))
                    if value_276.capacity != value_278:
                        value_276.owner = object()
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
                value_280 = state.global_t2p_rt_regexp_ts_compiledPrograms_1910___4748943afe.get()
                _stmt_stack[-1].append(value_280)
                if value_280 is None:
                    raise PortableFault(1, None)
                value_281 = value_280.get()
                _stmt_stack[-1].append(value_281)
                value_282 = local_t2p_l7482_7acc9980c1_268
                value_283 = value_281.capacity
                try:
                    value_281.cells.append(_Cell(value_282))
                    value_284 = len(value_281.cells)
                    value_281.capacity = value_283 if value_284 <= value_283 else max(value_284, max(1, value_283 * 2))
                    if value_281.capacity != value_283:
                        value_281.owner = object()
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
                value_285 = local_t2p_l7482_7acc9980c1_268
                _roots.operands[0].append(value_285)
                return value_285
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb = False
def fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, local_t2p_l7599_9180956d62_0):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb = True
    with state._heap.frame(state, (local_t2p_l7599_9180956d62_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7599_9180956d62_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l7600_5f2ad38e2a_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l7600_5f2ad38e2a_5)
                    value_8 = value_7
                local_t2p_l7601_eb1f900fbc_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7601_eb1f900fbc_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l7601_eb1f900fbc_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 - 1.0
                local_t2p_l7602_d87579b598_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_17 = local_t2p_l7602_d87579b598_15
                        value_18 = value_17 > 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l7601_eb1f900fbc_8
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = local_t2p_l7602_d87579b598_15
                            value_23 = value_22
                            if math.isnan(value_23):
                                value_23 = 0
                            elif math.isinf(value_23):
                                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                            else:
                                value_23 = int(value_23)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            if value_24 < 0 or value_24 >= len(value_21.cells):
                                raise PortableFault(1, None)
                            value_25 = value_21.cells[value_24].get()
                            value_26 = value_25 != 47.0
                            value_19 = value_26
                        value_27 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l7602_d87579b598_15
                            value_29 = value_28 - 1.0
                            local_t2p_l7602_d87579b598_15 = value_29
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
                value_30 = local_t2p_l7601_eb1f900fbc_8
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = 1.0
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = local_t2p_l7602_d87579b598_15
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_33 < 0 or value_36 < value_33 or value_36 > len(value_31.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_37 = _roots.keep(bytearray())
                for value_38 in range(value_33, value_36):
                    value_39 = _roots.keep(value_31.cells[value_38].get())
                    if not (0 <= value_39 <= 65535) or int(value_39) != value_39:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_40 = int(value_39)
                    value_37.append(value_40 & 255)
                    value_37.append(value_40 >> 8)
                try:
                    value_41 = value_37.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7601_eb1f900fbc_8
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7602_d87579b598_15
                value_46 = value_45 + 1.0
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = local_t2p_l7601_eb1f900fbc_8
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = len(value_50.cells)
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = float(value_52)
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_48 < 0 or value_55 < value_48 or value_55 > len(value_44.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_56 = _roots.keep(bytearray())
                for value_57 in range(value_48, value_55):
                    value_58 = _roots.keep(value_44.cells[value_57].get())
                    if not (0 <= value_58 <= 65535) or int(value_58) != value_58:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_59 = int(value_58)
                    value_56.append(value_59 & 255)
                    value_56.append(value_59 >> 8)
                try:
                    value_60 = value_56.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_881de94e997a.fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, value_42, value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981 = False
def fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da = False
def fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56920_done___in_5c228073da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_56920____fe86751dab(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_58017_done___in_ceea0c9dea = False
def fn_t2p_rt_regexp_ts_t2p_top_58017_done___in_ceea0c9dea(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_58017_done___in_ceea0c9dea"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_58017_done___in_ceea0c9dea, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_58017_done___in_ceea0c9dea:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_58017_done___in_ceea0c9dea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf(state)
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
