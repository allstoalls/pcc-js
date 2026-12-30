# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31 = False
def fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, local_t2p_l41_2e65edf862_0):
    "Generated function: fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31"
    global _linked_fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l41_2e65edf862_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_881de94e997a.fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _roots.keep(_Vector([value_5], 1))
                        local_t2p_l42_cf6373f4d7_6 = _roots.bind(_Cell(value_6))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l42_cf6373f4d7_6)
                    value_9 = value_8
                local_t2p_l43_afdf41e8b9_9 = value_9
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l41_2e65edf862_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(124.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_12, value_13)
                        value_15 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l43_afdf41e8b9_9
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l41_2e65edf862_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_881de94e997a.fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675(state, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = value_17.capacity
                            try:
                                value_17.cells.append(_Cell(value_20))
                                value_22 = len(value_17.cells)
                                value_17.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                                if value_17.capacity != value_21:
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
                value_23 = local_t2p_l43_afdf41e8b9_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_881de94e997a.fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff(state, value_24)
                _stmt_stack[-1].append(value_25)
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

_linked_fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55 = False
def fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, local_t2p_l112_d2555c70f0_4, local_t2p_l113_2af19f2002_5):
    "Generated function: fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55"
    global _linked_fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55, unit_4f482208d373, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55 = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, local_t2p_l112_d2555c70f0_4, local_t2p_l113_2af19f2002_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_7 = local_t2p_l108_d9cd7b3475_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
                local_t2p_l114_c1b047f1d0_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l108_d9cd7b3475_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[9].get() if value_12._addressed & (1 << 9) else value_12._fields[9])
                value_14 = value_13 + 1.0
                local_t2p_l115_7d3eede67d_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l108_d9cd7b3475_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l108_d9cd7b3475_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[9].get() if value_22._addressed & (1 << 9) else value_22._fields[9])
                value_24 = value_23 + 2.0
                if value_16 is not None:
                    raise value_16
                value_17._cell(9).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l110_ea352cdc7a_2.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = local_t2p_l109_9cb708f1bd_1.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_29 + value_34
                local_t2p_l116_1b5eaeac14_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_37 = _Cell(19.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l114_c1b047f1d0_9
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(20.0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l114_c1b047f1d0_9
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l111_90fcc95819_3.get()
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l112_d2555c70f0_4.get()
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l113_2af19f2002_5.get()
                        if value_47:
                            value_48 = 1.0
                        else:
                            value_48 = 0.0
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = 6.0 + 2.0
                        value_51 = local_t2p_l116_1b5eaeac14_35
                        value_52 = value_50 + value_51
                        value_53 = value_52 + 5.0
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(13.0)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l115_7d3eede67d_14
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _roots.keep(_Vector([value_37, value_39, value_40, value_42, value_44, value_46, value_49, value_54, value_55, value_57], 10))
                        local_t2p_l117_eddef7ff3e_58 = _roots.bind(_Cell(value_58))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l117_eddef7ff3e_58)
                    value_61 = value_60
                local_t2p_l118_0f6ac37989_61 = value_61
                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l118_0f6ac37989_61
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l110_ea352cdc7a_2.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_64, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l118_0f6ac37989_61
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l109_9cb708f1bd_1.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_69, value_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l118_0f6ac37989_61
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = value_74.capacity
                try:
                    value_74.cells.append(_Cell(21.0))
                    value_76 = len(value_74.cells)
                    value_74.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                    if value_74.capacity != value_75:
                        value_74.owner = object()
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
                value_77 = local_t2p_l118_0f6ac37989_61
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l114_c1b047f1d0_9
                value_80 = value_78.capacity
                try:
                    value_78.cells.append(_Cell(value_79))
                    value_81 = len(value_78.cells)
                    value_78.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                    if value_78.capacity != value_80:
                        value_78.owner = object()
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
                value_82 = local_t2p_l118_0f6ac37989_61
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l111_90fcc95819_3.get()
                value_85 = value_83.capacity
                try:
                    value_83.cells.append(_Cell(value_84))
                    value_86 = len(value_83.cells)
                    value_83.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                    if value_83.capacity != value_85:
                        value_83.owner = object()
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
                value_87 = local_t2p_l118_0f6ac37989_61
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l115_7d3eede67d_14
                value_90 = value_88.capacity
                try:
                    value_88.cells.append(_Cell(value_89))
                    value_91 = len(value_88.cells)
                    value_88.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                    if value_88.capacity != value_90:
                        value_88.owner = object()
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
                value_92 = local_t2p_l118_0f6ac37989_61
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = 6.0 + 2.0
                value_95 = local_t2p_l116_1b5eaeac14_35
                value_96 = value_94 + value_95
                value_97 = -(value_96)
                value_98 = value_93.capacity
                try:
                    value_93.cells.append(_Cell(value_97))
                    value_99 = len(value_93.cells)
                    value_93.capacity = value_98 if value_99 <= value_98 else max(value_99, max(1, value_98 * 2))
                    if value_93.capacity != value_98:
                        value_93.owner = object()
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
                value_100 = local_t2p_l108_d9cd7b3475_0.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l118_0f6ac37989_61
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_881de94e997a.fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454(state, value_101, value_103)
                _stmt_stack[-1].append(value_104)
                _roots.operands[0].append(value_104)
                return value_104
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66 = False
def fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66(state, local_t2p_l158_d72a5b5a82_0):
    "Generated function: fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66"
    global _linked_fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66, unit_74a9ef478e7d, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66 = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_3)
                local_t2p_l159_6525af1b89_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_6 = _Vector([], 0)
                        local_t2p_l160_dba3228c45_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l160_dba3228c45_6)
                    value_9 = value_8
                local_t2p_l161_56399994a4_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l159_6525af1b89_4
                value_12 = value_11 == 100.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l159_6525af1b89_4
                    value_15 = value_14 == 68.0
                    value_13 = value_15
                if value_13:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Cell(48.0)
                                value_17 = _Cell(57.0)
                                value_18 = _Vector([value_16, value_17], 2)
                                local_t2p_l162_8080691cd2_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l162_8080691cd2_18)
                            value_21 = value_20
                        local_t2p_l161_56399994a4_9.value = value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l159_6525af1b89_4
                        value_23 = value_22 == 119.0
                        value_24 = value_23
                        if not value_23:
                            value_25 = local_t2p_l159_6525af1b89_4
                            value_26 = value_25 == 87.0
                            value_24 = value_26
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = [_Cell(item) for item in (48.0, 57.0, 65.0, 90.0, 95.0, 95.0, 97.0, 122.0,)]
                                        value_28 = _Vector(value_27, 8)
                                        local_t2p_l163_2b47db7f96_28 = _roots.bind(_Cell(value_28))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_30 = _roots.keep(local_t2p_l163_2b47db7f96_28)
                                    value_31 = value_30
                                local_t2p_l161_56399994a4_9.value = value_31
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_32 = local_t2p_l159_6525af1b89_4
                                value_33 = value_32 == 115.0
                                value_34 = value_33
                                if not value_33:
                                    value_35 = local_t2p_l159_6525af1b89_4
                                    value_36 = value_35 == 83.0
                                    value_34 = value_36
                                if value_34:
                                    with _roots.heap.statement_context:
                                        def value_37():
                                            nonlocal local_t2p_l159_6525af1b89_4
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_38 = [_Cell(item) for item in (9.0, 13.0, 32.0, 32.0, 160.0, 160.0, 5760.0, 5760.0, 8192.0, 8202.0, 8232.0, 8233.0, 8239.0, 8239.0, 8287.0, 8287.0, 12288.0, 12288.0, 65279.0, 65279.0,)]
                                                    value_39 = _Vector(value_38, 20)
                                                    local_t2p_l164_eedf7b2887_39 = _roots.bind(_Cell(value_39))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_41 = _roots.keep(local_t2p_l164_eedf7b2887_39)
                                                value_42 = value_41
                                            return value_42
                                        value_43 = _roots.keep(value_37())
                                        local_t2p_l161_56399994a4_9.value = value_43
                                else:
                                    with _roots.heap.statement_context:
                                        def value_44():
                                            nonlocal local_t2p_l159_6525af1b89_4
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = _Vector([], 0)
                                                    local_t2p_l165_e9f40e69ab_45 = _roots.bind(_Cell(value_45))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_47 = _roots.keep(local_t2p_l165_e9f40e69ab_45)
                                                value_48 = value_47
                                            return value_48
                                        value_49 = _roots.keep(value_44())
                                        _roots.operands[0].append(value_49)
                                        return value_49
                            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l159_6525af1b89_4
                value_51 = value_50 == 119.0
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l159_6525af1b89_4
                    value_54 = value_53 == 87.0
                    value_52 = value_54
                value_55 = value_52
                if value_52:
                    value_56 = local_t2p_l158_d72a5b5a82_0.get()
                    _stmt_stack[-1].append(value_56)
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                    value_55 = value_58
                value_59 = value_55
                if value_55:
                    value_60 = local_t2p_l158_d72a5b5a82_0.get()
                    _stmt_stack[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
                    value_59 = value_62
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l161_56399994a4_9.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = value_64.capacity
                        try:
                            value_64.cells.append(_Cell(383.0))
                            value_66 = len(value_64.cells)
                            value_64.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_64.capacity != value_65:
                                value_64.owner = object()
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
                        value_67 = local_t2p_l161_56399994a4_9.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = value_68.capacity
                        try:
                            value_68.cells.append(_Cell(383.0))
                            value_70 = len(value_68.cells)
                            value_68.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                            if value_68.capacity != value_69:
                                value_68.owner = object()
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
                        value_71 = local_t2p_l161_56399994a4_9.get()
                        _stmt_stack[-1].append(value_71)
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = value_72.capacity
                        try:
                            value_72.cells.append(_Cell(8490.0))
                            value_74 = len(value_72.cells)
                            value_72.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                            if value_72.capacity != value_73:
                                value_72.owner = object()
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
                        value_75 = local_t2p_l161_56399994a4_9.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = value_76.capacity
                        try:
                            value_76.cells.append(_Cell(8490.0))
                            value_78 = len(value_76.cells)
                            value_76.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                            if value_76.capacity != value_77:
                                value_76.owner = object()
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
            try:
                value_79 = None
                try:
                    value_81 = local_t2p_l158_d72a5b5a82_0.get()
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    value_80 = value_82
                except PortableFault as value_83:
                    value_79 = value_83
                    value_80 = None
                value_84 = local_t2p_l158_d72a5b5a82_0.get()
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                value_87 = value_86 + 1.0
                if value_79 is not None:
                    raise value_79
                value_80._cell(1).value = value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l159_6525af1b89_4
                value_89 = value_88 == 68.0
                value_90 = value_89
                if not value_89:
                    value_91 = local_t2p_l159_6525af1b89_4
                    value_92 = value_91 == 87.0
                    value_90 = value_92
                value_93 = value_90
                if not value_90:
                    value_94 = local_t2p_l159_6525af1b89_4
                    value_95 = value_94 == 83.0
                    value_93 = value_95
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l161_56399994a4_9.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l158_d72a5b5a82_0.get()
                        _stmt_stack[-1].append(value_98)
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                        if value_100:
                            value_101 = 1114111.0
                        else:
                            value_101 = 65535.0
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_8464c6923070.fn_t2p_rt_regexp_ts_complement_21195____2cd48b9a1b(state, value_97, value_102)
                        _stmt_stack[-1].append(value_103)
                        _roots.operands[0].append(value_103)
                        return value_103
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l161_56399994a4_9.get()
                _roots.operands[0].append(value_104)
                return value_104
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

_linked_fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c = False
def fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c(state, local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c"
    global _linked_fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c, unit_4fb770ef35bb, unit_74a9ef478e7d, unit_ac73ed8aef22, unit_e9a86ac3d944, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c = True
    with state._heap.frame(state, (local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l218_d0778f7314_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_4)
                local_t2p_l220_e44eb8cb0e_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l220_e44eb8cb0e_5
                value_8 = value_7 == 40.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l220_e44eb8cb0e_5
                    value_11 = value_10 == 41.0
                    value_9 = value_11
                value_12 = value_9
                if not value_9:
                    value_13 = local_t2p_l220_e44eb8cb0e_5
                    value_14 = value_13 == 45.0
                    value_12 = value_14
                value_15 = value_12
                if not value_12:
                    value_16 = local_t2p_l220_e44eb8cb0e_5
                    value_17 = value_16 == 47.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l220_e44eb8cb0e_5
                    value_20 = value_19 == 91.0
                    value_18 = value_20
                value_21 = value_18
                if not value_18:
                    value_22 = local_t2p_l220_e44eb8cb0e_5
                    value_23 = value_22 == 93.0
                    value_21 = value_23
                value_24 = value_21
                if not value_21:
                    value_25 = local_t2p_l220_e44eb8cb0e_5
                    value_26 = value_25 == 123.0
                    value_24 = value_26
                value_27 = value_24
                if not value_24:
                    value_28 = local_t2p_l220_e44eb8cb0e_5
                    value_29 = value_28 == 124.0
                    value_27 = value_29
                value_30 = value_27
                if not value_27:
                    value_31 = local_t2p_l220_e44eb8cb0e_5
                    value_32 = value_31 == 125.0
                    value_30 = value_32
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l218_d0778f7314_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("Invalid character in character class")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l220_e44eb8cb0e_5
                value_38 = local_t2p_l218_d0778f7314_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(1.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_39, value_40)
                value_42 = value_37 == value_41
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l220_e44eb8cb0e_5
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_setPunctuator_26025____48a6ccb8b7(state, value_45)
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l220_e44eb8cb0e_5
                        value_49 = value_48 == 36.0
                        value_47 = value_49
                    value_50 = value_47
                    if not value_47:
                        value_51 = local_t2p_l220_e44eb8cb0e_5
                        value_52 = value_51 == 42.0
                        value_50 = value_52
                    value_53 = value_50
                    if not value_50:
                        value_54 = local_t2p_l220_e44eb8cb0e_5
                        value_55 = value_54 == 43.0
                        value_53 = value_55
                    value_56 = value_53
                    if not value_53:
                        value_57 = local_t2p_l220_e44eb8cb0e_5
                        value_58 = value_57 == 46.0
                        value_56 = value_58
                    value_59 = value_56
                    if not value_56:
                        value_60 = local_t2p_l220_e44eb8cb0e_5
                        value_61 = value_60 == 63.0
                        value_59 = value_61
                    value_62 = value_59
                    if not value_59:
                        value_63 = local_t2p_l220_e44eb8cb0e_5
                        value_64 = value_63 == 94.0
                        value_62 = value_64
                    value_43 = value_62
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l218_d0778f7314_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("Invalid set operation in character class")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l220_e44eb8cb0e_5
                value_70 = value_69 == 92.0
                value_71 = value_70
                if value_70:
                    value_72 = local_t2p_l218_d0778f7314_0.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(1.0)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_73, value_74)
                    value_76 = value_75 == 113.0
                    value_71 = value_76
                value_77 = value_71
                if value_71:
                    value_78 = local_t2p_l218_d0778f7314_0.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(2.0)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_79, value_80)
                    value_82 = value_81 == 123.0
                    value_77 = value_82
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_83 = _Cell("t2p: Unicode set string disjunction requires variable-length alternatives")
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_83)
                        _stmt_stack[-1].append(value_84)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l218_d0778f7314_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l219_02df5149c4_1.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c(state, value_86, value_88)
                return value_89
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_exec_50099____2664200972 = False
def fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, local_t2p_l464_06b95a23fa_0, local_t2p_l465_674f3ec0aa_1):
    "Generated function: fn_t2p_rt_regexp_ts_exec_50099____2664200972"
    global _linked_fn_t2p_rt_regexp_ts_exec_50099____2664200972, unit_232313f05355, unit_851cbb19034b, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_exec_50099____2664200972:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_exec_50099____2664200972 = True
    with state._heap.frame(state, (local_t2p_l464_06b95a23fa_0, local_t2p_l465_674f3ec0aa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l464_06b95a23fa_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("exec")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l466_b2a921a891_6 = value_6
                _roots.scopes[-1].append(local_t2p_l466_b2a921a891_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l466_b2a921a891_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_9)
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l466_b2a921a891_6
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2(state, value_13)
                    value_15 = not (value_14)
                    value_11 = value_15
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l466_b2a921a891_6
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l464_06b95a23fa_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l465_674f3ec0aa_1.get()
                                    value_21 = value_20
                                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                    value_23 = _Cell(value_22)
                                    value_24 = _Vector([value_23], 1)
                                    local_t2p_l467_77efe3b9a4_24 = _roots.bind(_Cell(value_24))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_26 = _roots.keep(local_t2p_l467_77efe3b9a4_24)
                                value_27 = value_26
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_17, value_19, value_28)
                            _stmt_stack[-1].append(value_29)
                            local_t2p_l468_2160f67ed6_29 = value_29
                            _roots.scopes[-1].append(local_t2p_l468_2160f67ed6_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l468_2160f67ed6_29
                            value_32 = value_31.tag
                            value_33 = value_32 != 7
                            value_34 = value_33
                            if value_33:
                                value_35 = local_t2p_l468_2160f67ed6_29
                                value_36 = value_35.tag
                                value_37 = value_36 != 1
                                value_34 = value_37
                            if value_34:
                                _stmt_stack.append([])
                                try:
                                    value_38 = _Cell("RegExp exec method returned something other than an Object or null")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    _roots.operands[0].append(value_39)
                                    return value_39
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_40 = local_t2p_l468_2160f67ed6_29
                            _roots.operands[0].append(value_40)
                            return value_40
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
                value_41 = local_t2p_l464_06b95a23fa_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l465_674f3ec0aa_1.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_regExpExec_48748____8f8a311af9(state, value_42, value_44)
                _stmt_stack[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf = False
def fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf, unit_5a6dc32cde16, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf = True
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
                value_3 = _Cell("exec")
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_regexp_ts_builtinExec_50486____71d01df8b7.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524 = False
def fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524, unit_3d0c4d3b503e, unit_4fb770ef35bb, unit_5229676a188f, unit_881de94e997a, unit_e6652cdee45c, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0, argument1):
                        return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_1()
                    return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1):
                        return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_16()
                    return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e(state, value_3, value_6, value_9, value_12, value_15, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6 = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6"
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6, unit_232313f05355, unit_4f482208d373, unit_5a6dc32cde16, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6 = True
    with state._heap.frame(state, (local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l639_d53044111a_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l639_d53044111a_1.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    value_10 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _reference_identity(value_9) == _reference_identity(value_10)
                    value_7 = value_11
                if value_7:
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l639_d53044111a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = value_13.tag
                value_15 = value_14 != 7
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l639_d53044111a_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17.tag != 7:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._read_tag_1ace6f09ebc9cd(value_20, _roots.operands[-1])
                    value_22 = value_21 != 22
                    value_16 = value_22
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l638_6444e06f1d_0.get()
                        value_24 = value_23 == "g"
                        if value_24:
                            value_25 = "global"
                        else:
                            value_26 = local_t2p_l638_6444e06f1d_0.get()
                            value_27 = value_26 == "i"
                            if value_27:
                                value_28 = "ignoreCase"
                            else:
                                value_29 = local_t2p_l638_6444e06f1d_0.get()
                                value_30 = value_29 == "m"
                                if value_30:
                                    value_31 = "multiline"
                                else:
                                    value_32 = local_t2p_l638_6444e06f1d_0.get()
                                    value_33 = value_32 == "s"
                                    if value_33:
                                        value_34 = "dotAll"
                                    else:
                                        value_35 = local_t2p_l638_6444e06f1d_0.get()
                                        value_36 = value_35 == "u"
                                        if value_36:
                                            value_37 = "unicode"
                                        else:
                                            value_38 = local_t2p_l638_6444e06f1d_0.get()
                                            value_39 = value_38 == "y"
                                            if value_39:
                                                value_40 = "sticky"
                                            else:
                                                value_41 = local_t2p_l638_6444e06f1d_0.get()
                                                value_42 = value_41 == "d"
                                                if value_42:
                                                    value_43 = "hasIndices"
                                                else:
                                                    value_43 = "unicodeSets"
                                                value_40 = value_43
                                            value_37 = value_40
                                        value_34 = value_37
                                    value_31 = value_34
                                value_28 = value_31
                            value_25 = value_28
                        local_t2p_l641_85da2fe7a1_43 = value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l641_85da2fe7a1_43
                        value_46 = value_45 + " getter called on non-RegExp object"
                        value_47 = "RegExp.prototype." + value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        _roots.operands[0].append(value_49)
                        return value_49
                    except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l639_d53044111a_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l638_6444e06f1d_0.get()
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_4f482208d373.fn_t2p_rt_regexp_ts_hasFlag_45799____b1d1edc924(state, value_51, value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c = False
def fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45 = False
def fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee = False
def fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68951____a5d375eee5(state)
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
