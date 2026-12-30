from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
from pcc_js.runtime.units.runtime_source import decorators_2cae6c2710 as unit_1165fc0d5f66
from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
from pcc_js.runtime.units.runtime_source import host_watch_30381e44af as unit_7170dd567298
from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
from pcc_js.runtime.units.runtime_source import private_fields_6e200e0c66 as unit_82fe66313db2
from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
from pcc_js.runtime.units.runtime_source import dynamic_scope_5ca393ba81 as unit_f957848ece40
from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563

def _zero_25eaeffadb79e2():
    return False

def _copy_25eaeffadb79e2(value, deep=False):
    return value

def _store_25eaeffadb79e2(previous, value):
    return value

def _equal_25eaeffadb79e2(left, right):
    return left == right

def _zero_4c8a208324b4df():
    return _UNINITIALIZED

def _copy_4c8a208324b4df(value, deep=False):
    return value

def _store_4c8a208324b4df(previous, value):
    return value

def _equal_4c8a208324b4df(left, right):
    return left == right

def _zero_c4c6dfa582008f():
    return ''

def _copy_c4c6dfa582008f(value, deep=False):
    return value

def _store_c4c6dfa582008f(previous, value):
    return value

def _equal_c4c6dfa582008f(left, right):
    return left == right

def _zero_062cc0f1afef0c():
    return None

def _copy_062cc0f1afef0c(value, deep=False):
    return value

def _store_062cc0f1afef0c(previous, value):
    return value

def _equal_062cc0f1afef0c(left, right):
    return left == right

def _zero_7bc36148b89082():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_zero_33e0dd155dffea()), _Cell(_zero_cf47aa713f0633())])

def _copy_7bc36148b89082(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, (payload[0].get(), payload[1].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_copy_33e0dd155dffea(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7bc36148b89082(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 3 and (True, False, False,)[tag]:
        return tag
    if tag == 0:
        field0 = value._read(0)
        value._read(1)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_7bc36148b89082(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_7bc36148b89082(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_33e0dd155dffea(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_7bc36148b89082(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_7b93b434992665():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_zero_e8d5e65a1384c3())])

def _copy_7b93b434992665(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_copy_e8d5e65a1384c3(value.cells[0].get(), deep))])
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, [_Cell(_copy_33e0dd155dffea(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, [_Cell(_copy_33e0dd155dffea(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [_Cell(_copy_7bc36148b89082(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, [_Cell(_copy_eacdeeaa4d7191(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7b93b434992665(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 6 and (True, True, True, False, False, True,)[tag]:
        return tag
    if tag == 0:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 1:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 2:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 5:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_7b93b434992665(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_7b93b434992665(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_e8d5e65a1384c3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_33e0dd155dffea(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_33e0dd155dffea(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_7bc36148b89082(previous.cells[0].value, values[0])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_eacdeeaa4d7191(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_7b93b434992665(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_e8d5e65a1384c3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 1:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_7bc36148b89082(left.cells[0].get(), right.cells[0].get())
    if left.tag == 4:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_eacdeeaa4d7191(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_a682d6cd6e3fc3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0

def _copy_a682d6cd6e3fc3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a682d6cd6e3fc3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a682d6cd6e3fc3(previous, value):
    return value

def _equal_a682d6cd6e3fc3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_f170232bf178d6():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, [])

def _copy_f170232bf178d6(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, [_Cell(_copy_3621e05e027233(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, [_Cell(_copy_c6ebd5bb45e029(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, [_Cell(_copy_46b0d2e63ed320(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_a4d77831b1328e(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_a80d49f985c1c7(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(6, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[1].get(), deep)), _Cell(_copy_46b0d2e63ed320(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_a05c75e46417b9(value.cells[1].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, [_Cell(_copy_4aea1976960181(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, [_Cell(_copy_44d6e5d0080af4(value.cells[0].get(), deep)), _Cell(_copy_250a8bfd9d5c88(value.cells[1].get(), deep)), _Cell(_copy_22dd1cf1a5b2a5(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_2bdf0ed13e6b6a(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, [_Cell(_copy_d0f4dbf7bdebd8(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, [_Cell(_copy_d0f4dbf7bdebd8(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, [_Cell(_copy_58fec3ae6561e1(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, [_Cell(_copy_58fec3ae6561e1(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(22, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_66d27c86a963d0(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, [_Cell(_copy_d09874aba3b86e(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, [_Cell(_copy_67932d7c1927b7(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, [_Cell(_copy_597fa247313ac7(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, [_Cell(_copy_64506c345e6a45(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, [_Cell(_copy_14c017d1e02b81(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, [_Cell(_copy_852028d53136f7(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, [_Cell(_copy_27277b90e56328(value.cells[0].get(), deep)), _Cell(_copy_e73a625f139767(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, [_Cell(_copy_404adf8866b4e6(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_46b0d2e63ed320(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, [_Cell(_copy_864ec40c404f96(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, [_Cell(_copy_e76c9df5bbe4a7(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [_Cell(_copy_4aea1976960181(value.cells[0].get(), deep)), _Cell(_copy_dd13e61ea76522(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f170232bf178d6(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 38 and (True, True, True, True, True, True, False, True, True, True, True, False, True, True, True, False, True, True, True, True, True, False, False, True, True, True, True, True, True, True, True, True, True, True, True, False, True, True,)[tag]:
        return tag
    if tag == 0:
        return tag
    if tag == 1:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 2:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 3:
        field0 = value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
            operands.append(field2)
        return tag
    if tag == 4:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 5:
        value._read(0)
        field1 = value._read(1)
        value._read(2)
        value._read(3)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 7:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 8:
        value._read(0)
        return tag
    if tag == 9:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 10:
        value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        value._read(3)
        if operands is not None:
            operands.append(field1)
            operands.append(field2)
        return tag
    if tag == 12:
        return tag
    if tag == 13:
        return tag
    if tag == 14:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 16:
        field0 = value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        field3 = value._read(3)
        field4 = value._read(4)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
            operands.append(field2)
            operands.append(field3)
            operands.append(field4)
        return tag
    if tag == 17:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 18:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 19:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 20:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 23:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 24:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 25:
        return tag
    if tag == 26:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 27:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 28:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 29:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 30:
        field0 = value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
        return tag
    if tag == 31:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 32:
        value._read(0)
        field1 = value._read(1)
        value._read(2)
        value._read(3)
        field4 = value._read(4)
        field5 = value._read(5)
        if operands is not None:
            operands.append(field1)
            operands.append(field4)
            operands.append(field5)
        return tag
    if tag == 33:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 34:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 36:
        return tag
    if tag == 37:
        return tag
    retained = _copy_f170232bf178d6(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_f170232bf178d6(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_3621e05e027233(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_c6ebd5bb45e029(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_46b0d2e63ed320(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_a4d77831b1328e(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_a80d49f985c1c7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_e18b50ad06c684(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_46b0d2e63ed320(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_67932d7c1927b7(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_a05c75e46417b9(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_e18b50ad06c684(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_4aea1976960181(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_e18b50ad06c684(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_44d6e5d0080af4(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_250a8bfd9d5c88(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_22dd1cf1a5b2a5(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_2bdf0ed13e6b6a(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_d0f4dbf7bdebd8(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_d0f4dbf7bdebd8(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_58fec3ae6561e1(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_58fec3ae6561e1(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_66d27c86a963d0(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_d09874aba3b86e(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_67932d7c1927b7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_597fa247313ac7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_64506c345e6a45(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_14c017d1e02b81(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_852028d53136f7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_27277b90e56328(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_e73a625f139767(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_404adf8866b4e6(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_46b0d2e63ed320(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_864ec40c404f96(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_e76c9df5bbe4a7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 35:
        previous.cells[0].value = _store_4aea1976960181(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_dd13e61ea76522(previous.cells[1].value, values[1])
        return previous
    if value.tag == 36:
        return previous
    if value.tag == 37:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_f170232bf178d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_3621e05e027233(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_c6ebd5bb45e029(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_46b0d2e63ed320(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_a4d77831b1328e(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_a80d49f985c1c7(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_e18b50ad06c684(left.cells[1].get(), right.cells[1].get()) and _equal_46b0d2e63ed320(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get()) and _equal_67932d7c1927b7(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_a05c75e46417b9(left.cells[1].get(), right.cells[1].get()) and _equal_e18b50ad06c684(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_4aea1976960181(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_e18b50ad06c684(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_44d6e5d0080af4(left.cells[0].get(), right.cells[0].get()) and _equal_250a8bfd9d5c88(left.cells[1].get(), right.cells[1].get()) and _equal_22dd1cf1a5b2a5(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_2bdf0ed13e6b6a(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_d0f4dbf7bdebd8(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_d0f4dbf7bdebd8(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_58fec3ae6561e1(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_58fec3ae6561e1(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_66d27c86a963d0(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_d09874aba3b86e(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_67932d7c1927b7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_597fa247313ac7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_64506c345e6a45(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_14c017d1e02b81(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_852028d53136f7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_27277b90e56328(left.cells[0].get(), right.cells[0].get()) and _equal_e73a625f139767(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_404adf8866b4e6(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_46b0d2e63ed320(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_864ec40c404f96(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_e76c9df5bbe4a7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 35:
        return _equal_4aea1976960181(left.cells[0].get(), right.cells[0].get()) and _equal_dd13e61ea76522(left.cells[1].get(), right.cells[1].get())
    if left.tag == 36:
        return True
    if left.tag == 37:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dd13e61ea76522():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0

def _copy_dd13e61ea76522(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(1, [_Cell(_copy_e290f51511bbcd(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dd13e61ea76522(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_dd13e61ea76522(previous, value):
    return value

def _equal_dd13e61ea76522(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_e290f51511bbcd(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_e18b50ad06c684():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0

def _copy_e18b50ad06c684(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, [_Cell(_copy_6452d6f697a666(value.cells[0].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, [_Cell(_copy_de879ed23c0f1c(value.cells[0].get(), deep))])
    if value.tag == 8:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e18b50ad06c684(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 9:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e18b50ad06c684(previous, value):
    return value

def _equal_e18b50ad06c684(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_25eaeffadb79e2(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_6452d6f697a666(left._read(0), right._read(0))
    if left.tag == 7:
        return _equal_de879ed23c0f1c(left._read(0), right._read(0))
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_6bad7628d9e983():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0

def _copy_6bad7628d9e983(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6bad7628d9e983(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6bad7628d9e983(previous, value):
    return value

def _equal_6bad7628d9e983(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_ed91b409e5b4e9():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0

def _copy_ed91b409e5b4e9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(6, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ed91b409e5b4e9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 7:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b0, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ed91b409e5b4e9(previous, value):
    return value

def _equal_ed91b409e5b4e9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_25eaeffadb79e2(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_4a70b9ca1e02de():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0

def _copy_4a70b9ca1e02de(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, [_Cell(_copy_d1bba3764bf7b2(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4a70b9ca1e02de(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 3:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4a70b9ca1e02de(previous, value):
    return value

def _equal_4a70b9ca1e02de(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_d1bba3764bf7b2(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_45c604a1f57700():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_d1bba3764bf7b2())])

def _copy_45c604a1f57700(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_d1bba3764bf7b2(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[2].get(), deep)), _Cell(_copy_937f2fd751f955(value.cells[3].get(), deep))])
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, [_Cell(_copy_937f2fd751f955(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_937f2fd751f955(value.cells[1].get(), deep))])
    if value.tag == 4:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, [_Cell(_copy_36db047ce8050f(value.cells[0].get(), deep)), _Cell(_copy_145470c8a2decb(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_45c604a1f57700(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 5:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (2, 4, 1, 2, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_45c604a1f57700(previous, value):
    return value

def _equal_45c604a1f57700(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_d1bba3764bf7b2(left._read(1), right._read(1))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_937f2fd751f955(left._read(3), right._read(3))
    if left.tag == 2:
        return _equal_937f2fd751f955(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_937f2fd751f955(left._read(1), right._read(1))
    if left.tag == 4:
        return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_46b28546271a00():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0

def _copy_46b28546271a00(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(1, [_Cell(_copy_9a6503f2c94f7e(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_46b28546271a00(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_46b28546271a00(previous, value):
    return value

def _equal_46b28546271a00(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_9a6503f2c94f7e(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_2b3c5710eadecf():
    return None

def _copy_2b3c5710eadecf(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2b3c5710eadecf(previous, value):
    return value

def _equal_2b3c5710eadecf(left, right):
    return left == right

def _zero_bdc3543508f323():
    return None

def _copy_bdc3543508f323(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_bdc3543508f323(previous, value):
    return value

def _equal_bdc3543508f323(left, right):
    return left == right

def _zero_331bbb3546a991():
    return None

def _copy_331bbb3546a991(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_331bbb3546a991(previous, value):
    return value

def _equal_331bbb3546a991(left, right):
    return left == right

def _zero_89a6bfb55ac724():
    return None

def _copy_89a6bfb55ac724(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_89a6bfb55ac724(previous, value):
    return value

def _equal_89a6bfb55ac724(left, right):
    return left == right

def _zero_141885695f4d02():
    return None

def _copy_141885695f4d02(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_141885695f4d02(previous, value):
    return value

def _equal_141885695f4d02(left, right):
    return left == right

def _zero_6229ffb1a5df41():
    return None

def _copy_6229ffb1a5df41(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_6229ffb1a5df41(previous, value):
    return value

def _equal_6229ffb1a5df41(left, right):
    return left == right

def _zero_e290f51511bbcd():
    return None

def _copy_e290f51511bbcd(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_e290f51511bbcd(previous, value):
    return value

def _equal_e290f51511bbcd(left, right):
    return left == right

def _zero_9ac46bd487e389():
    return None

def _copy_9ac46bd487e389(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9ac46bd487e389(previous, value):
    return value

def _equal_9ac46bd487e389(left, right):
    return left == right

def _zero_97ea5c2c70cb8d():
    return None

def _copy_97ea5c2c70cb8d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_97ea5c2c70cb8d(previous, value):
    return value

def _equal_97ea5c2c70cb8d(left, right):
    return left == right

def _zero_145470c8a2decb():
    return None

def _copy_145470c8a2decb(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_145470c8a2decb(previous, value):
    return value

def _equal_145470c8a2decb(left, right):
    return left == right

def _zero_bc061e33838cd3():
    return None

def _copy_bc061e33838cd3(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_bc061e33838cd3(previous, value):
    return value

def _equal_bc061e33838cd3(left, right):
    return left == right

def _zero_937f2fd751f955():
    return None

def _copy_937f2fd751f955(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_937f2fd751f955(previous, value):
    return value

def _equal_937f2fd751f955(left, right):
    return left == right

def _zero_3bb0e34936d110():
    return None

def _copy_3bb0e34936d110(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3bb0e34936d110(previous, value):
    return value

def _equal_3bb0e34936d110(left, right):
    return left == right

def _zero_2f38a1772621f1():
    return None

def _copy_2f38a1772621f1(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2f38a1772621f1(previous, value):
    return value

def _equal_2f38a1772621f1(left, right):
    return left == right

def _zero_d7ce7730bc1402():
    return None

def _copy_d7ce7730bc1402(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_d7ce7730bc1402(previous, value):
    return value

def _equal_d7ce7730bc1402(left, right):
    return left == right

def _zero_b160ee87c691cd():
    return None

def _copy_b160ee87c691cd(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_b160ee87c691cd(previous, value):
    return value

def _equal_b160ee87c691cd(left, right):
    return left == right

def _zero_2bdf0ed13e6b6a():
    return None

def _copy_2bdf0ed13e6b6a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2bdf0ed13e6b6a(previous, value):
    return value

def _equal_2bdf0ed13e6b6a(left, right):
    return left == right

def _zero_a80d49f985c1c7():
    return None

def _copy_a80d49f985c1c7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a80d49f985c1c7(previous, value):
    return value

def _equal_a80d49f985c1c7(left, right):
    return left == right

def _zero_721367278a26ba():
    return None

def _copy_721367278a26ba(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_721367278a26ba(previous, value):
    return value

def _equal_721367278a26ba(left, right):
    return left == right

def _zero_250a8bfd9d5c88():
    return None

def _copy_250a8bfd9d5c88(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_250a8bfd9d5c88(previous, value):
    return value

def _equal_250a8bfd9d5c88(left, right):
    return left == right

def _zero_a05c75e46417b9():
    return None

def _copy_a05c75e46417b9(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a05c75e46417b9(previous, value):
    return value

def _equal_a05c75e46417b9(left, right):
    return left == right

def _zero_67932d7c1927b7():
    return None

def _copy_67932d7c1927b7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_67932d7c1927b7(previous, value):
    return value

def _equal_67932d7c1927b7(left, right):
    return left == right

def _zero_22dd1cf1a5b2a5():
    return None

def _copy_22dd1cf1a5b2a5(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_22dd1cf1a5b2a5(previous, value):
    return value

def _equal_22dd1cf1a5b2a5(left, right):
    return left == right

def _zero_4aea1976960181():
    return None

def _copy_4aea1976960181(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_4aea1976960181(previous, value):
    return value

def _equal_4aea1976960181(left, right):
    return left == right

def _zero_44d6e5d0080af4():
    return None

def _copy_44d6e5d0080af4(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_44d6e5d0080af4(previous, value):
    return value

def _equal_44d6e5d0080af4(left, right):
    return left == right

def _zero_236a89dd49f2ed():
    return None

def _copy_236a89dd49f2ed(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_236a89dd49f2ed(previous, value):
    return value

def _equal_236a89dd49f2ed(left, right):
    return left == right

def _zero_d2cb16dbf93003():
    return None

def _copy_d2cb16dbf93003(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_d2cb16dbf93003(previous, value):
    return value

def _equal_d2cb16dbf93003(left, right):
    return left == right

def _zero_33e0dd155dffea():
    return None

def _copy_33e0dd155dffea(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_33e0dd155dffea(previous, value):
    return value

def _equal_33e0dd155dffea(left, right):
    return left == right

def _zero_ad488ecab7f601():
    return None

def _copy_ad488ecab7f601(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_ad488ecab7f601(previous, value):
    return value

def _equal_ad488ecab7f601(left, right):
    return left == right

def _zero_581dfafa0f836b():
    return None

def _copy_581dfafa0f836b(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_581dfafa0f836b(previous, value):
    return value

def _equal_581dfafa0f836b(left, right):
    return left == right

def _zero_d6d3d99f4428c1():
    return 0

def _copy_d6d3d99f4428c1(value, deep=False):
    return value

def _store_d6d3d99f4428c1(previous, value):
    return value

def _equal_d6d3d99f4428c1(left, right):
    return left == right

def _zero_073f6ba6801047():
    return 0

def _copy_073f6ba6801047(value, deep=False):
    return value

def _store_073f6ba6801047(previous, value):
    return value

def _equal_073f6ba6801047(left, right):
    return left == right

def _zero_78fe137819865d():
    return 0

def _copy_78fe137819865d(value, deep=False):
    return value

def _store_78fe137819865d(previous, value):
    return value

def _equal_78fe137819865d(left, right):
    return left == right

def _zero_37f3a8b5d63c0d():
    return 0

def _copy_37f3a8b5d63c0d(value, deep=False):
    return value

def _store_37f3a8b5d63c0d(previous, value):
    return value

def _equal_37f3a8b5d63c0d(left, right):
    return left == right

def _zero_f6594df3739460():
    return 0

def _copy_f6594df3739460(value, deep=False):
    return value

def _store_f6594df3739460(previous, value):
    return value

def _equal_f6594df3739460(left, right):
    return left == right

def _zero_314709f454bb2e():
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_zero_cf47aa713f0633(), _zero_e18b50ad06c684(), _zero_1b70f491f92c94())

def _copy_314709f454bb2e(value, deep=False):
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_copy_cf47aa713f0633(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_1b70f491f92c94(value._read(2), deep))

def _store_314709f454bb2e(previous, value):
    if not isinstance(previous, unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    return previous

def _equal_314709f454bb2e(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_1b70f491f92c94(left._read(2), right._read(2))

def _zero_353b588c5e3708():
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(_zero_6bfd1fe41c1dfb(), _zero_8a76a1bd70f2c7(), _zero_cf47aa713f0633(), _zero_6338865ee9f298(), _zero_cf47aa713f0633())

def _copy_353b588c5e3708(value, deep=False):
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(_copy_6bfd1fe41c1dfb(value._read(0), deep), _copy_8a76a1bd70f2c7(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_6338865ee9f298(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep))

def _store_353b588c5e3708(previous, value):
    if not isinstance(previous, unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_353b588c5e3708(left, right):
    return _equal_6bfd1fe41c1dfb(left._read(0), right._read(0)) and _equal_8a76a1bd70f2c7(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_6338865ee9f298(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4))

def _zero_16ccccb74b44d7():
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(_zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_33e0dd155dffea())

def _copy_16ccccb74b44d7(value, deep=False):
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(_copy_25eaeffadb79e2(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_33e0dd155dffea(value._read(3), deep))

def _store_16ccccb74b44d7(previous, value):
    if not isinstance(previous, unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_16ccccb74b44d7(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_33e0dd155dffea(left._read(3), right._read(3))

def _zero_b8fe10dd8a1ed5():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_b8fe10dd8a1ed5(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_b8fe10dd8a1ed5(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_b8fe10dd8a1ed5(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_6bd9df5a0747fb():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_6bd9df5a0747fb(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_6bd9df5a0747fb(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_6bd9df5a0747fb(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_09acc56a16dc85():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(_zero_e8d5e65a1384c3(), _zero_7bc36148b89082(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_09acc56a16dc85(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(_copy_e8d5e65a1384c3(value._read(0), deep), _copy_7bc36148b89082(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_09acc56a16dc85(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, _store_7bc36148b89082(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_09acc56a16dc85(left, right):
    return _equal_e8d5e65a1384c3(left._read(0), right._read(0)) and _equal_7bc36148b89082(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_14e7b0106672e6():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_zero_c4c6dfa582008f(), _zero_46b0d2e63ed320())

def _copy_14e7b0106672e6(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_copy_c4c6dfa582008f(value._read(0), deep), _copy_46b0d2e63ed320(value._read(1), deep))

def _store_14e7b0106672e6(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_14e7b0106672e6(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_46b0d2e63ed320(left._read(1), right._read(1))

def _zero_e4608c465bfb12():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_e4608c465bfb12(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_copy_e18b50ad06c684(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_e4608c465bfb12(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_e4608c465bfb12(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_d2570de331b3bc():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_zero_a75abdae52809b(), _zero_1b70f491f92c94(), _zero_e18b50ad06c684(), _zero_46b0d2e63ed320(), _zero_33e0dd155dffea(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_270df70fcdffa4(), _zero_64335ca40b48de(), _zero_a446f50c91a1a6(), _zero_a93c93cf73d69c())

def _copy_d2570de331b3bc(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_copy_a75abdae52809b(value._read(0), deep), _copy_1b70f491f92c94(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_46b0d2e63ed320(value._read(3), deep), _copy_33e0dd155dffea(value._read(4), deep), _copy_e18b50ad06c684(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_270df70fcdffa4(value._read(9), deep), _copy_64335ca40b48de(value._read(10), deep), _copy_a446f50c91a1a6(value._read(11), deep), _copy_a93c93cf73d69c(value._read(12), deep))

def _store_d2570de331b3bc(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_e18b50ad06c684(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_d2570de331b3bc(left, right):
    return _equal_a75abdae52809b(left._read(0), right._read(0)) and _equal_1b70f491f92c94(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_46b0d2e63ed320(left._read(3), right._read(3)) and _equal_33e0dd155dffea(left._read(4), right._read(4)) and _equal_e18b50ad06c684(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_270df70fcdffa4(left._read(9), right._read(9)) and _equal_64335ca40b48de(left._read(10), right._read(10)) and _equal_a446f50c91a1a6(left._read(11), right._read(11)) and _equal_a93c93cf73d69c(left._read(12), right._read(12))

def _zero_e72f8c309582c0():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_zero_c4c6dfa582008f(), _zero_689ea360522c27())

def _copy_e72f8c309582c0(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_copy_c4c6dfa582008f(value._read(0), deep), _copy_689ea360522c27(value._read(1), deep))

def _store_e72f8c309582c0(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_e72f8c309582c0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_689ea360522c27(left._read(1), right._read(1))

def _zero_128f7c50672151():
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(_zero_be596f1864d39b(), _zero_be596f1864d39b())

def _copy_128f7c50672151(value, deep=False):
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(_copy_be596f1864d39b(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep))

def _store_128f7c50672151(previous, value):
    if not isinstance(previous, unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_128f7c50672151(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))

def _zero_e0f4d69c07630a():
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(_zero_be596f1864d39b(), _zero_cf47aa713f0633())

def _copy_e0f4d69c07630a(value, deep=False):
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_e0f4d69c07630a(previous, value):
    if not isinstance(previous, unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_e0f4d69c07630a(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_017af8d937d5c5():
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(_zero_25eaeffadb79e2(), _zero_be596f1864d39b())

def _copy_017af8d937d5c5(value, deep=False):
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(_copy_25eaeffadb79e2(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep))

def _store_017af8d937d5c5(previous, value):
    if not isinstance(previous, unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_017af8d937d5c5(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))

def _zero_efe3c75f710954():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(_zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_efe3c75f710954(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(_copy_c4c6dfa582008f(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep))

def _store_efe3c75f710954(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_efe3c75f710954(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1))

def _zero_7c8473ece691fe():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2())

def _copy_7c8473ece691fe(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_7c8473ece691fe(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_7c8473ece691fe(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_edc8d8aa72add9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_zero_46b0d2e63ed320(), _zero_46b0d2e63ed320(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633(), _zero_a682d6cd6e3fc3())

def _copy_edc8d8aa72add9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_copy_46b0d2e63ed320(value._read(0), deep), _copy_46b0d2e63ed320(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_a682d6cd6e3fc3(value._read(4), deep))

def _store_edc8d8aa72add9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_a682d6cd6e3fc3(previous._peek(4), field4))
    return previous

def _equal_edc8d8aa72add9(left, right):
    return _equal_46b0d2e63ed320(left._read(0), right._read(0)) and _equal_46b0d2e63ed320(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_a682d6cd6e3fc3(left._read(4), right._read(4))

def _zero_4faab36eb1dc25():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(_zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_96083a85c1e84c())

def _copy_4faab36eb1dc25(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(_copy_25eaeffadb79e2(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_96083a85c1e84c(value._read(3), deep))

def _store_4faab36eb1dc25(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_4faab36eb1dc25(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_96083a85c1e84c(left._read(3), right._read(3))

def _zero_fbb3225dce48ed():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(_zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_fbb3225dce48ed(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_fbb3225dce48ed(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_fbb3225dce48ed(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_3e159b032183b0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_4aea1976960181(), _zero_25eaeffadb79e2())

def _copy_3e159b032183b0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_copy_c4c6dfa582008f(value._read(0), deep), _copy_145470c8a2decb(value._read(1), deep), _copy_4aea1976960181(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_3e159b032183b0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_3e159b032183b0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1)) and _equal_4aea1976960181(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_77de80d7d1141a():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_77de80d7d1141a(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_77de80d7d1141a(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_77de80d7d1141a(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_b31b277a222b7c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_b31b277a222b7c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_copy_e18b50ad06c684(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_b31b277a222b7c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_b31b277a222b7c(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5198dbacf06232():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_zero_be596f1864d39b(), _zero_e18b50ad06c684())

def _copy_5198dbacf06232(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_copy_be596f1864d39b(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_5198dbacf06232(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_5198dbacf06232(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_687165ac2e1df0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_zero_e76c9df5bbe4a7(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_687165ac2e1df0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_copy_e76c9df5bbe4a7(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_687165ac2e1df0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_687165ac2e1df0(left, right):
    return _equal_e76c9df5bbe4a7(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_973fa7c102d29d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_zero_cf47aa713f0633())

def _copy_973fa7c102d29d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_copy_cf47aa713f0633(value._read(0), deep))

def _store_973fa7c102d29d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_973fa7c102d29d(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_2cd9063b8aa915():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_2cd9063b8aa915(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_copy_e18b50ad06c684(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_2cd9063b8aa915(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_2cd9063b8aa915(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_d4e7a4f17710ba():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_zero_e18b50ad06c684(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_e18b50ad06c684())

def _copy_d4e7a4f17710ba(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_copy_e18b50ad06c684(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep))

def _store_d4e7a4f17710ba(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    return previous

def _equal_d4e7a4f17710ba(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3))

def _zero_e46ab371522255():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_zero_d2cb16dbf93003())

def _copy_e46ab371522255(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_copy_d2cb16dbf93003(value._read(0), deep))

def _store_e46ab371522255(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_e46ab371522255(left, right):
    return _equal_d2cb16dbf93003(left._read(0), right._read(0))

def _zero_e7e06d6c6bb3e9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2())

def _copy_e7e06d6c6bb3e9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_e7e06d6c6bb3e9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_e7e06d6c6bb3e9(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_988beb5be3ff3d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_988beb5be3ff3d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_988beb5be3ff3d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_988beb5be3ff3d(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_85324b403b0425():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_9ac46bd487e389())

def _copy_85324b403b0425(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_copy_c4c6dfa582008f(value._read(0), deep), _copy_145470c8a2decb(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_85324b403b0425(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_85324b403b0425(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_e924c50606b8c7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_bdd9f7ddc394c0(), _zero_6bad7628d9e983(), _zero_cf47aa713f0633(), _zero_f170232bf178d6(), _zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_46b0d2e63ed320())

def _copy_e924c50606b8c7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_copy_e18b50ad06c684(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_bdd9f7ddc394c0(value._read(3), deep), _copy_6bad7628d9e983(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_f170232bf178d6(value._read(6), deep), _copy_e18b50ad06c684(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_25eaeffadb79e2(value._read(10), deep), _copy_c4c6dfa582008f(value._read(11), deep), _copy_f1ca25e7a6e0a6(value._read(12), deep), _copy_46b0d2e63ed320(value._read(13), deep))

def _store_e924c50606b8c7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_6bad7628d9e983(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, _store_f170232bf178d6(previous._peek(6), field6))
    previous._write(7, _store_e18b50ad06c684(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    return previous

def _equal_e924c50606b8c7(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_bdd9f7ddc394c0(left._read(3), right._read(3)) and _equal_6bad7628d9e983(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_f170232bf178d6(left._read(6), right._read(6)) and _equal_e18b50ad06c684(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_25eaeffadb79e2(left._read(10), right._read(10)) and _equal_c4c6dfa582008f(left._read(11), right._read(11)) and _equal_f1ca25e7a6e0a6(left._read(12), right._read(12)) and _equal_46b0d2e63ed320(left._read(13), right._read(13))

def _zero_a82cfa0adc0240():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_zero_cf47aa713f0633(), _zero_e18b50ad06c684(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_a82cfa0adc0240(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_copy_cf47aa713f0633(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_a82cfa0adc0240(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_a82cfa0adc0240(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_29fbc6a6a401e8():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_29fbc6a6a401e8(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_29fbc6a6a401e8(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_29fbc6a6a401e8(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_161d63f911d88b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_161d63f911d88b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_161d63f911d88b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_161d63f911d88b(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_c6e63f4b7182f9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_zero_472e7f17ffd688(), _zero_9490195b316401())

def _copy_c6e63f4b7182f9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_copy_472e7f17ffd688(value._read(0), deep), _copy_9490195b316401(value._read(1), deep))

def _store_c6e63f4b7182f9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_c6e63f4b7182f9(left, right):
    return _equal_472e7f17ffd688(left._read(0), right._read(0)) and _equal_9490195b316401(left._read(1), right._read(1))

def _zero_5e15b24170a252():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_5e15b24170a252(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_5e15b24170a252(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_5e15b24170a252(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_9e6e731cc41628():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_9e6e731cc41628(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_9e6e731cc41628(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_9e6e731cc41628(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_495fc1b95dbe19():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(_zero_e18b50ad06c684())

def _copy_495fc1b95dbe19(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(_copy_e18b50ad06c684(value._read(0), deep))

def _store_495fc1b95dbe19(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294):
        return value
    field0 = value._read(0)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    return previous

def _equal_495fc1b95dbe19(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0))

def _zero_bf451443f295bc():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(_zero_67932d7c1927b7(), _zero_67932d7c1927b7(), _zero_67932d7c1927b7(), _zero_67932d7c1927b7(), _zero_67932d7c1927b7(), _zero_67932d7c1927b7())

def _copy_bf451443f295bc(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(_copy_67932d7c1927b7(value._read(0), deep), _copy_67932d7c1927b7(value._read(1), deep), _copy_67932d7c1927b7(value._read(2), deep), _copy_67932d7c1927b7(value._read(3), deep), _copy_67932d7c1927b7(value._read(4), deep), _copy_67932d7c1927b7(value._read(5), deep))

def _store_bf451443f295bc(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_bf451443f295bc(left, right):
    return _equal_67932d7c1927b7(left._read(0), right._read(0)) and _equal_67932d7c1927b7(left._read(1), right._read(1)) and _equal_67932d7c1927b7(left._read(2), right._read(2)) and _equal_67932d7c1927b7(left._read(3), right._read(3)) and _equal_67932d7c1927b7(left._read(4), right._read(4)) and _equal_67932d7c1927b7(left._read(5), right._read(5))

def _zero_d701a2c1c26064():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_zero_be596f1864d39b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_d701a2c1c26064(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_copy_be596f1864d39b(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_f1ca25e7a6e0a6(value._read(6), deep))

def _store_d701a2c1c26064(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    return previous

def _equal_d701a2c1c26064(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_f1ca25e7a6e0a6(left._read(6), right._read(6))

def _zero_6d3ad1c6585783():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(_zero_46b0d2e63ed320(), _zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_6d3ad1c6585783(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(_copy_46b0d2e63ed320(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_be596f1864d39b(value._read(3), deep), _copy_be596f1864d39b(value._read(4), deep), _copy_be596f1864d39b(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep))

def _store_6d3ad1c6585783(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_6d3ad1c6585783(left, right):
    return _equal_46b0d2e63ed320(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_be596f1864d39b(left._read(3), right._read(3)) and _equal_be596f1864d39b(left._read(4), right._read(4)) and _equal_be596f1864d39b(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7))

def _zero_90ccad754f2e94():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(_zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684())

def _copy_90ccad754f2e94(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(_copy_e18b50ad06c684(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep))

def _store_90ccad754f2e94(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    return previous

def _equal_90ccad754f2e94(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3))

def _zero_fd40872b28ffea():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(_zero_c4c6dfa582008f(), _zero_e18b50ad06c684())

def _copy_fd40872b28ffea(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(_copy_c4c6dfa582008f(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_fd40872b28ffea(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_fd40872b28ffea(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_a8425efc2ec141():
    return unit_e9780ac52faa.Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(_zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_a8425efc2ec141(value, deep=False):
    return unit_e9780ac52faa.Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep))

def _store_a8425efc2ec141(previous, value):
    if not isinstance(previous, unit_e9780ac52faa.Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_a8425efc2ec141(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7))

def _zero_9331592d6674be():
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(_zero_46b0d2e63ed320(), _zero_d3ccf15c18d46e(), _zero_46b0d2e63ed320())

def _copy_9331592d6674be(value, deep=False):
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(_copy_46b0d2e63ed320(value._read(0), deep), _copy_d3ccf15c18d46e(value._read(1), deep), _copy_46b0d2e63ed320(value._read(2), deep))

def _store_9331592d6674be(previous, value):
    if not isinstance(previous, unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_9331592d6674be(left, right):
    return _equal_46b0d2e63ed320(left._read(0), right._read(0)) and _equal_d3ccf15c18d46e(left._read(1), right._read(1)) and _equal_46b0d2e63ed320(left._read(2), right._read(2))

def _zero_44b2581d017072():
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(_zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_46b0d2e63ed320())

def _copy_44b2581d017072(value, deep=False):
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(_copy_25eaeffadb79e2(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_46b0d2e63ed320(value._read(2), deep))

def _store_44b2581d017072(previous, value):
    if not isinstance(previous, unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    return previous

def _equal_44b2581d017072(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_46b0d2e63ed320(left._read(2), right._read(2))

def _zero_604b9397f6c38e():
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(_zero_f1ca25e7a6e0a6(), _zero_46b0d2e63ed320(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e290f51511bbcd())

def _copy_604b9397f6c38e(value, deep=False):
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_46b0d2e63ed320(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep), _copy_e290f51511bbcd(value._read(4), deep))

def _store_604b9397f6c38e(previous, value):
    if not isinstance(previous, unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    previous._write(4, field4)
    return previous

def _equal_604b9397f6c38e(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_46b0d2e63ed320(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3)) and _equal_e290f51511bbcd(left._read(4), right._read(4))

def _zero_e3bc8f23d613b5():
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(_zero_be596f1864d39b(), _zero_cf47aa713f0633())

def _copy_e3bc8f23d613b5(value, deep=False):
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_e3bc8f23d613b5(previous, value):
    if not isinstance(previous, unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_e3bc8f23d613b5(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_4eb2fb18789823():
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(_zero_e18b50ad06c684(), _zero_e18b50ad06c684())

def _copy_4eb2fb18789823(value, deep=False):
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_4eb2fb18789823(previous, value):
    if not isinstance(previous, unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_4eb2fb18789823(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_611f2599b596b8():
    return unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(_zero_8a76a1bd70f2c7(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_33e0dd155dffea(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684())

def _copy_611f2599b596b8(value, deep=False):
    return unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(_copy_8a76a1bd70f2c7(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_e18b50ad06c684(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_e18b50ad06c684(value._read(7), deep), _copy_e18b50ad06c684(value._read(8), deep), _copy_33e0dd155dffea(value._read(9), deep), _copy_25eaeffadb79e2(value._read(10), deep), _copy_e18b50ad06c684(value._read(11), deep))

def _store_611f2599b596b8(previous, value):
    if not isinstance(previous, unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_e18b50ad06c684(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, _store_e18b50ad06c684(previous._peek(7), field7))
    previous._write(8, _store_e18b50ad06c684(previous._peek(8), field8))
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, _store_e18b50ad06c684(previous._peek(11), field11))
    return previous

def _equal_611f2599b596b8(left, right):
    return _equal_8a76a1bd70f2c7(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_e18b50ad06c684(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_e18b50ad06c684(left._read(7), right._read(7)) and _equal_e18b50ad06c684(left._read(8), right._read(8)) and _equal_33e0dd155dffea(left._read(9), right._read(9)) and _equal_25eaeffadb79e2(left._read(10), right._read(10)) and _equal_e18b50ad06c684(left._read(11), right._read(11))

def _zero_c0ca61086ce839():
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(_zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_c0ca61086ce839(value, deep=False):
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(_copy_c4c6dfa582008f(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_c0ca61086ce839(previous, value):
    if not isinstance(previous, unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_c0ca61086ce839(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_78c406a725b87f():
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(_zero_cf47aa713f0633(), _zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_78c406a725b87f(value, deep=False):
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(_copy_cf47aa713f0633(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_78c406a725b87f(previous, value):
    if not isinstance(previous, unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_78c406a725b87f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_6c862dfeab71fd():
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_6c862dfeab71fd(value, deep=False):
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_6c862dfeab71fd(previous, value):
    if not isinstance(previous, unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_6c862dfeab71fd(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_a9d3a867666335():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_a9d3a867666335(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep))

def _store_a9d3a867666335(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_a9d3a867666335(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9))

def _zero_77738a5a208213():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_77738a5a208213(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_cf47aa713f0633(value._read(10), deep))

def _store_77738a5a208213(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    return previous

def _equal_77738a5a208213(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_cf47aa713f0633(left._read(10), right._read(10))

def _zero_80658277fc054f():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_be596f1864d39b())

def _copy_80658277fc054f(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_be596f1864d39b(value._read(9), deep))

def _store_80658277fc054f(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_80658277fc054f(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_be596f1864d39b(left._read(9), right._read(9))

def _zero_ca7d39a67c0b2b():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f())

def _copy_ca7d39a67c0b2b(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_ca7d39a67c0b2b(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_ca7d39a67c0b2b(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_3cf40b866553e5():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(_zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_3cf40b866553e5(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_3cf40b866553e5(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_3cf40b866553e5(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_33965aa5d5ac88():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_be596f1864d39b())

def _copy_33965aa5d5ac88(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_cf47aa713f0633(value._read(10), deep), _copy_cf47aa713f0633(value._read(11), deep), _copy_cf47aa713f0633(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep), _copy_be596f1864d39b(value._read(14), deep))

def _store_33965aa5d5ac88(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    return previous

def _equal_33965aa5d5ac88(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_cf47aa713f0633(left._read(10), right._read(10)) and _equal_cf47aa713f0633(left._read(11), right._read(11)) and _equal_cf47aa713f0633(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13)) and _equal_be596f1864d39b(left._read(14), right._read(14))

def _zero_aff6dfebea7f11():
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_aff6dfebea7f11(value, deep=False):
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_aff6dfebea7f11(previous, value):
    if not isinstance(previous, unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_aff6dfebea7f11(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_a239ab5c5eaa6f():
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_a239ab5c5eaa6f(value, deep=False):
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_a239ab5c5eaa6f(previous, value):
    if not isinstance(previous, unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_a239ab5c5eaa6f(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_6b219f1b7d154d():
    return unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(_zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_6b219f1b7d154d(value, deep=False):
    return unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_6b219f1b7d154d(previous, value):
    if not isinstance(previous, unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_6b219f1b7d154d(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_a644d344940744():
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977(_zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f())

def _copy_a644d344940744(value, deep=False):
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_a644d344940744(previous, value):
    if not isinstance(previous, unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_a644d344940744(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_36251667d6a53f():
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_36251667d6a53f(value, deep=False):
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep))

def _store_36251667d6a53f(previous, value):
    if not isinstance(previous, unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_36251667d6a53f(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2))

def _zero_cf1ebdf3bb66eb():
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f())

def _copy_cf1ebdf3bb66eb(value, deep=False):
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_cf1ebdf3bb66eb(previous, value):
    if not isinstance(previous, unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_cf1ebdf3bb66eb(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_6b69a91fb72bb8():
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_zero_c4c6dfa582008f(), _zero_23b06f490e6fa7())

def _copy_6b69a91fb72bb8(value, deep=False):
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_copy_c4c6dfa582008f(value._read(0), deep), _copy_23b06f490e6fa7(value._read(1), deep))

def _store_6b69a91fb72bb8(previous, value):
    if not isinstance(previous, unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_6b69a91fb72bb8(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_23b06f490e6fa7(left._read(1), right._read(1))

def _zero_601f791077f9b5():
    return unit_6b6e53409227.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(_zero_fea0e486f4c6c2(), _zero_cf47aa713f0633())

def _copy_601f791077f9b5(value, deep=False):
    return unit_6b6e53409227.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(_copy_fea0e486f4c6c2(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_601f791077f9b5(previous, value):
    if not isinstance(previous, unit_6b6e53409227.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_601f791077f9b5(left, right):
    return _equal_fea0e486f4c6c2(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_3483b85937d657():
    return unit_6b6e53409227.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(_zero_c4c6dfa582008f(), _zero_be596f1864d39b())

def _copy_3483b85937d657(value, deep=False):
    return unit_6b6e53409227.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(_copy_c4c6dfa582008f(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep))

def _store_3483b85937d657(previous, value):
    if not isinstance(previous, unit_6b6e53409227.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_3483b85937d657(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))

def _zero_a284fee3b92aee():
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_1028____e1581794af(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f())

def _copy_a284fee3b92aee(value, deep=False):
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_1028____e1581794af(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep))

def _store_a284fee3b92aee(previous, value):
    if not isinstance(previous, unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_1028____e1581794af):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_a284fee3b92aee(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2))

def _zero_336a7b0958d011():
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(_zero_be596f1864d39b(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_e18b50ad06c684(), _zero_f1ca25e7a6e0a6(), _zero_25eaeffadb79e2(), _zero_46b0d2e63ed320(), _zero_f1ca25e7a6e0a6())

def _copy_336a7b0958d011(value, deep=False):
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(_copy_be596f1864d39b(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep), _copy_f1ca25e7a6e0a6(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_46b0d2e63ed320(value._read(6), deep), _copy_f1ca25e7a6e0a6(value._read(7), deep))

def _store_336a7b0958d011(previous, value):
    if not isinstance(previous, unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_336a7b0958d011(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3)) and _equal_f1ca25e7a6e0a6(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_46b0d2e63ed320(left._read(6), right._read(6)) and _equal_f1ca25e7a6e0a6(left._read(7), right._read(7))

def _zero_6f4b96ba74eda9():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(_zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6(), _zero_3e387ad30a1a05())

def _copy_6f4b96ba74eda9(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(_copy_c4c6dfa582008f(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_f1ca25e7a6e0a6(value._read(3), deep), _copy_3e387ad30a1a05(value._read(4), deep))

def _store_6f4b96ba74eda9(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_6f4b96ba74eda9(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_f1ca25e7a6e0a6(left._read(3), right._read(3)) and _equal_3e387ad30a1a05(left._read(4), right._read(4))

def _zero_7f9df20fe8edc0():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(_zero_ed91b409e5b4e9(), _zero_101d3b099831ff())

def _copy_7f9df20fe8edc0(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(_copy_ed91b409e5b4e9(value._read(0), deep), _copy_101d3b099831ff(value._read(1), deep))

def _store_7f9df20fe8edc0(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, _store_ed91b409e5b4e9(previous._peek(0), field0))
    previous._write(1, field1)
    return previous

def _equal_7f9df20fe8edc0(left, right):
    return _equal_ed91b409e5b4e9(left._read(0), right._read(0)) and _equal_101d3b099831ff(left._read(1), right._read(1))

def _zero_0e1e39cdf3207c():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(_zero_25eaeffadb79e2(), _zero_dadbf39cb1744c(), _zero_c4c6dfa582008f())

def _copy_0e1e39cdf3207c(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(_copy_25eaeffadb79e2(value._read(0), deep), _copy_dadbf39cb1744c(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep))

def _store_0e1e39cdf3207c(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_0e1e39cdf3207c(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_dadbf39cb1744c(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2))

def _zero_8213d468864e40():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(_zero_d65277b1dd5947(), _zero_5f41f3c6238d3d(), _zero_101d3b099831ff(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_8213d468864e40(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(_copy_d65277b1dd5947(value._read(0), deep), _copy_5f41f3c6238d3d(value._read(1), deep), _copy_101d3b099831ff(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep))

def _store_8213d468864e40(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_8213d468864e40(left, right):
    return _equal_d65277b1dd5947(left._read(0), right._read(0)) and _equal_5f41f3c6238d3d(left._read(1), right._read(1)) and _equal_101d3b099831ff(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4))

def _zero_391112fe7034da():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_zero_36db047ce8050f(), _zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_9ac46bd487e389())

def _copy_391112fe7034da(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_copy_36db047ce8050f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_145470c8a2decb(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

def _store_391112fe7034da(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_391112fe7034da(left, right):
    return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_145470c8a2decb(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

def _zero_544eeea8188b56():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_937f2fd751f955())

def _copy_544eeea8188b56(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_937f2fd751f955(value._read(2), deep))

def _store_544eeea8188b56(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_544eeea8188b56(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_937f2fd751f955(left._read(2), right._read(2))

def _zero_a43ccd332be742():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(_zero_491ad11d29300c(), _zero_cf47aa713f0633())

def _copy_a43ccd332be742(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(_copy_491ad11d29300c(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_a43ccd332be742(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_a43ccd332be742(left, right):
    return _equal_491ad11d29300c(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_4c030f7fc718c8():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(_zero_36db047ce8050f(), _zero_c4c6dfa582008f())

def _copy_4c030f7fc718c8(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(_copy_36db047ce8050f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_4c030f7fc718c8(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_4c030f7fc718c8(left, right):
    return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_5136f2edf6ea75():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(_zero_36db047ce8050f(), _zero_3bb0e34936d110(), _zero_2f38a1772621f1(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_e73a625f139767(), _zero_aeb60ac7e561b7())

def _copy_5136f2edf6ea75(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(_copy_36db047ce8050f(value._read(0), deep), _copy_3bb0e34936d110(value._read(1), deep), _copy_2f38a1772621f1(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_e18b50ad06c684(value._read(9), deep), _copy_e73a625f139767(value._read(10), deep), _copy_aeb60ac7e561b7(value._read(11), deep))

def _store_5136f2edf6ea75(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, _store_e18b50ad06c684(previous._peek(9), field9))
    previous._write(10, field10)
    previous._write(11, field11)
    return previous

def _equal_5136f2edf6ea75(left, right):
    return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_3bb0e34936d110(left._read(1), right._read(1)) and _equal_2f38a1772621f1(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_e18b50ad06c684(left._read(9), right._read(9)) and _equal_e73a625f139767(left._read(10), right._read(10)) and _equal_aeb60ac7e561b7(left._read(11), right._read(11))

def _zero_f59d1a29065208():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(_zero_14d64c47cc97dc(), _zero_cf47aa713f0633())

def _copy_f59d1a29065208(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(_copy_14d64c47cc97dc(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_f59d1a29065208(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1486____57f3042224):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_f59d1a29065208(left, right):
    return _equal_14d64c47cc97dc(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_d33b500c465e55():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_zero_475ff460d33171(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_d7ce7730bc1402(), _zero_97ea5c2c70cb8d(), _zero_581dfafa0f836b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_14d64c47cc97dc(), _zero_14d64c47cc97dc(), _zero_5c67a6a7e1010b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684())

def _copy_d33b500c465e55(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_copy_475ff460d33171(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_d7ce7730bc1402(value._read(4), deep), _copy_97ea5c2c70cb8d(value._read(5), deep), _copy_581dfafa0f836b(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_14d64c47cc97dc(value._read(10), deep), _copy_14d64c47cc97dc(value._read(11), deep), _copy_5c67a6a7e1010b(value._read(12), deep), _copy_25eaeffadb79e2(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_cf47aa713f0633(value._read(16), deep), _copy_25eaeffadb79e2(value._read(17), deep), _copy_e18b50ad06c684(value._read(18), deep))

def _store_d33b500c465e55(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    field15 = value._read(15)
    field16 = value._read(16)
    field17 = value._read(17)
    field18 = value._read(18)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    previous._write(15, field15)
    previous._write(16, field16)
    previous._write(17, field17)
    previous._write(18, _store_e18b50ad06c684(previous._peek(18), field18))
    return previous

def _equal_d33b500c465e55(left, right):
    return _equal_475ff460d33171(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_d7ce7730bc1402(left._read(4), right._read(4)) and _equal_97ea5c2c70cb8d(left._read(5), right._read(5)) and _equal_581dfafa0f836b(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_14d64c47cc97dc(left._read(10), right._read(10)) and _equal_14d64c47cc97dc(left._read(11), right._read(11)) and _equal_5c67a6a7e1010b(left._read(12), right._read(12)) and _equal_25eaeffadb79e2(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_cf47aa713f0633(left._read(16), right._read(16)) and _equal_25eaeffadb79e2(left._read(17), right._read(17)) and _equal_e18b50ad06c684(left._read(18), right._read(18))

def _zero_f1b24fd082e048():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_zero_cf47aa713f0633(), _zero_e18b50ad06c684())

def _copy_f1b24fd082e048(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_copy_cf47aa713f0633(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_f1b24fd082e048(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_f1b24fd082e048(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_f5578ccfbe1fc0():
    return unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_f5578ccfbe1fc0(value, deep=False):
    return unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_copy_c4c6dfa582008f(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_e18b50ad06c684(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep))

def _store_f5578ccfbe1fc0(previous, value):
    if not isinstance(previous, unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, _store_e18b50ad06c684(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_f5578ccfbe1fc0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_e18b50ad06c684(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9))

def _zero_6f954d3f1f9c02():
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(_zero_c4c6dfa582008f(), _zero_e18b50ad06c684())

def _copy_6f954d3f1f9c02(value, deep=False):
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(_copy_c4c6dfa582008f(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_6f954d3f1f9c02(previous, value):
    if not isinstance(previous, unit_82fe66313db2.Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_6f954d3f1f9c02(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_bc38342f76ba48():
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(_zero_689ea360522c27(), _zero_c4c6dfa582008f(), _zero_e18b50ad06c684())

def _copy_bc38342f76ba48(value, deep=False):
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(_copy_689ea360522c27(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep))

def _store_bc38342f76ba48(previous, value):
    if not isinstance(previous, unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Field_459____3ddcced144):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    return previous

def _equal_bc38342f76ba48(left, right):
    return _equal_689ea360522c27(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2))

def _zero_d33c96691999f0():
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(_zero_db84317adbf8b4())

def _copy_d33c96691999f0(value, deep=False):
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(_copy_db84317adbf8b4(value._read(0), deep))

def _store_d33c96691999f0(previous, value):
    if not isinstance(previous, unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_d33c96691999f0(left, right):
    return _equal_db84317adbf8b4(left._read(0), right._read(0))

def _zero_4b0530b62bd74f():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(_zero_de879ed23c0f1c(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2())

def _copy_4b0530b62bd74f(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(_copy_de879ed23c0f1c(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep), _copy_e18b50ad06c684(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep))

def _store_4b0530b62bd74f(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    previous._write(4, _store_e18b50ad06c684(previous._peek(4), field4))
    previous._write(5, field5)
    return previous

def _equal_4b0530b62bd74f(left, right):
    return _equal_de879ed23c0f1c(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3)) and _equal_e18b50ad06c684(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5))

def _zero_fdbb9e3bdf5beb():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684())

def _copy_fdbb9e3bdf5beb(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep))

def _store_fdbb9e3bdf5beb(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    return previous

def _equal_fdbb9e3bdf5beb(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2))

def _zero_b43acf0acf2779():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(_zero_cf47aa713f0633())

def _copy_b43acf0acf2779(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(_copy_cf47aa713f0633(value._read(0), deep))

def _store_b43acf0acf2779(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_b43acf0acf2779(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_29b4e7f2c0313a():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(_zero_25eaeffadb79e2())

def _copy_29b4e7f2c0313a(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(_copy_25eaeffadb79e2(value._read(0), deep))

def _store_29b4e7f2c0313a(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_29b4e7f2c0313a(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0))

def _zero_23393b10331626():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134(_zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_23393b10331626(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134(_copy_e18b50ad06c684(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep))

def _store_23393b10331626(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_23393b10331626(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5))

def _zero_9d8284addf2f91():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(_zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b())

def _copy_9d8284addf2f91(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(_copy_be596f1864d39b(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_be596f1864d39b(value._read(2), deep), _copy_be596f1864d39b(value._read(3), deep))

def _store_9d8284addf2f91(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_9d8284addf2f91(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_be596f1864d39b(left._read(2), right._read(2)) and _equal_be596f1864d39b(left._read(3), right._read(3))

def _zero_77a72d4422be88():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_77a72d4422be88(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep), _copy_f1ca25e7a6e0a6(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_e18b50ad06c684(value._read(10), deep), _copy_c4c6dfa582008f(value._read(11), deep), _copy_cf47aa713f0633(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep), _copy_25eaeffadb79e2(value._read(14), deep))

def _store_77a72d4422be88(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, _store_e18b50ad06c684(previous._peek(10), field10))
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    return previous

def _equal_77a72d4422be88(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7)) and _equal_f1ca25e7a6e0a6(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_e18b50ad06c684(left._read(10), right._read(10)) and _equal_c4c6dfa582008f(left._read(11), right._read(11)) and _equal_cf47aa713f0633(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13)) and _equal_25eaeffadb79e2(left._read(14), right._read(14))

def _zero_1925e3a2b7d001():
    return unit_7687066f878b.Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(_zero_e18b50ad06c684(), _zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_1925e3a2b7d001(value, deep=False):
    return unit_7687066f878b.Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(_copy_e18b50ad06c684(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_1925e3a2b7d001(previous, value):
    if not isinstance(previous, unit_7687066f878b.Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_1925e3a2b7d001(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_5598ff65d20c40():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_zero_6b22e45f2d4053(), _zero_46b28546271a00(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684(), _zero_4aea1976960181(), _zero_97ea5c2c70cb8d(), _zero_97ea5c2c70cb8d())

def _copy_5598ff65d20c40(value, deep=False):
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_copy_6b22e45f2d4053(value._read(0), deep), _copy_46b28546271a00(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_e18b50ad06c684(value._read(4), deep), _copy_4aea1976960181(value._read(5), deep), _copy_97ea5c2c70cb8d(value._read(6), deep), _copy_97ea5c2c70cb8d(value._read(7), deep))

def _store_5598ff65d20c40(previous, value):
    if not isinstance(previous, unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, _store_46b28546271a00(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_e18b50ad06c684(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_5598ff65d20c40(left, right):
    return _equal_6b22e45f2d4053(left._read(0), right._read(0)) and _equal_46b28546271a00(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_e18b50ad06c684(left._read(4), right._read(4)) and _equal_4aea1976960181(left._read(5), right._read(5)) and _equal_97ea5c2c70cb8d(left._read(6), right._read(6)) and _equal_97ea5c2c70cb8d(left._read(7), right._read(7))

def _zero_f9c9b50bc00146():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_zero_cf47aa713f0633(), _zero_5b6c84b009baf6(), _zero_e18b50ad06c684(), _zero_46b0d2e63ed320())

def _copy_f9c9b50bc00146(value, deep=False):
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_copy_cf47aa713f0633(value._read(0), deep), _copy_5b6c84b009baf6(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_46b0d2e63ed320(value._read(3), deep))

def _store_f9c9b50bc00146(previous, value):
    if not isinstance(previous, unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_f9c9b50bc00146(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_5b6c84b009baf6(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_46b0d2e63ed320(left._read(3), right._read(3))

def _zero_825b8d99d13659():
    return unit_8216e04c66d9.Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(_zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_825b8d99d13659(value, deep=False):
    return unit_8216e04c66d9.Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_825b8d99d13659(previous, value):
    if not isinstance(previous, unit_8216e04c66d9.Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_825b8d99d13659(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_1aedee3b65c205():
    return None

def _copy_1aedee3b65c205(value, deep=False):
    return value

def _store_1aedee3b65c205(previous, value):
    return value

def _equal_1aedee3b65c205(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_798c909ec39116():
    return None

def _copy_798c909ec39116(value, deep=False):
    return value

def _store_798c909ec39116(previous, value):
    return value

def _equal_798c909ec39116(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_363b4c9a7d5117():
    return None

def _copy_363b4c9a7d5117(value, deep=False):
    return value

def _store_363b4c9a7d5117(previous, value):
    return value

def _equal_363b4c9a7d5117(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4cb3647a76e2ff():
    return None

def _copy_4cb3647a76e2ff(value, deep=False):
    return value

def _store_4cb3647a76e2ff(previous, value):
    return value

def _equal_4cb3647a76e2ff(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_025a7b24ab89d2():
    return None

def _copy_025a7b24ab89d2(value, deep=False):
    return value

def _store_025a7b24ab89d2(previous, value):
    return value

def _equal_025a7b24ab89d2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2a162de3bcf52e():
    return None

def _copy_2a162de3bcf52e(value, deep=False):
    return value

def _store_2a162de3bcf52e(previous, value):
    return value

def _equal_2a162de3bcf52e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_eacdeeaa4d7191():
    return None

def _copy_eacdeeaa4d7191(value, deep=False):
    return value

def _store_eacdeeaa4d7191(previous, value):
    return value

def _equal_eacdeeaa4d7191(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a42bec0d051419():
    return None

def _copy_a42bec0d051419(value, deep=False):
    return value

def _store_a42bec0d051419(previous, value):
    return value

def _equal_a42bec0d051419(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7b05cc78496d30():
    return None

def _copy_7b05cc78496d30(value, deep=False):
    return value

def _store_7b05cc78496d30(previous, value):
    return value

def _equal_7b05cc78496d30(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0b5cb44981a973():
    return None

def _copy_0b5cb44981a973(value, deep=False):
    return value

def _store_0b5cb44981a973(previous, value):
    return value

def _equal_0b5cb44981a973(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_689ea360522c27():
    return None

def _copy_689ea360522c27(value, deep=False):
    return value

def _store_689ea360522c27(previous, value):
    return value

def _equal_689ea360522c27(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6b7cf45a000a3e():
    return None

def _copy_6b7cf45a000a3e(value, deep=False):
    return value

def _store_6b7cf45a000a3e(previous, value):
    return value

def _equal_6b7cf45a000a3e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c4870fc2c68ee8():
    return None

def _copy_c4870fc2c68ee8(value, deep=False):
    return value

def _store_c4870fc2c68ee8(previous, value):
    return value

def _equal_c4870fc2c68ee8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7738abc17d92b6():
    return None

def _copy_7738abc17d92b6(value, deep=False):
    return value

def _store_7738abc17d92b6(previous, value):
    return value

def _equal_7738abc17d92b6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bd727060eb70f7():
    return None

def _copy_bd727060eb70f7(value, deep=False):
    return value

def _store_bd727060eb70f7(previous, value):
    return value

def _equal_bd727060eb70f7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5239f7a8ea8e95():
    return None

def _copy_5239f7a8ea8e95(value, deep=False):
    return value

def _store_5239f7a8ea8e95(previous, value):
    return value

def _equal_5239f7a8ea8e95(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0df7593fec4b13():
    return None

def _copy_0df7593fec4b13(value, deep=False):
    return value

def _store_0df7593fec4b13(previous, value):
    return value

def _equal_0df7593fec4b13(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_38be4aff9faa67():
    return None

def _copy_38be4aff9faa67(value, deep=False):
    return value

def _store_38be4aff9faa67(previous, value):
    return value

def _equal_38be4aff9faa67(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d0f4dbf7bdebd8():
    return None

def _copy_d0f4dbf7bdebd8(value, deep=False):
    return value

def _store_d0f4dbf7bdebd8(previous, value):
    return value

def _equal_d0f4dbf7bdebd8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a3b485712f1cba():
    return None

def _copy_a3b485712f1cba(value, deep=False):
    return value

def _store_a3b485712f1cba(previous, value):
    return value

def _equal_a3b485712f1cba(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aa51a1849fa1cc():
    return None

def _copy_aa51a1849fa1cc(value, deep=False):
    return value

def _store_aa51a1849fa1cc(previous, value):
    return value

def _equal_aa51a1849fa1cc(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4b33fc404c64ee():
    return None

def _copy_4b33fc404c64ee(value, deep=False):
    return value

def _store_4b33fc404c64ee(previous, value):
    return value

def _equal_4b33fc404c64ee(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a4d77831b1328e():
    return None

def _copy_a4d77831b1328e(value, deep=False):
    return value

def _store_a4d77831b1328e(previous, value):
    return value

def _equal_a4d77831b1328e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64506c345e6a45():
    return None

def _copy_64506c345e6a45(value, deep=False):
    return value

def _store_64506c345e6a45(previous, value):
    return value

def _equal_64506c345e6a45(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e76c9df5bbe4a7():
    return None

def _copy_e76c9df5bbe4a7(value, deep=False):
    return value

def _store_e76c9df5bbe4a7(previous, value):
    return value

def _equal_e76c9df5bbe4a7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_864ec40c404f96():
    return None

def _copy_864ec40c404f96(value, deep=False):
    return value

def _store_864ec40c404f96(previous, value):
    return value

def _equal_864ec40c404f96(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c6ebd5bb45e029():
    return None

def _copy_c6ebd5bb45e029(value, deep=False):
    return value

def _store_c6ebd5bb45e029(previous, value):
    return value

def _equal_c6ebd5bb45e029(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_852028d53136f7():
    return None

def _copy_852028d53136f7(value, deep=False):
    return value

def _store_852028d53136f7(previous, value):
    return value

def _equal_852028d53136f7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_14c017d1e02b81():
    return None

def _copy_14c017d1e02b81(value, deep=False):
    return value

def _store_14c017d1e02b81(previous, value):
    return value

def _equal_14c017d1e02b81(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a75abdae52809b():
    return None

def _copy_a75abdae52809b(value, deep=False):
    return value

def _store_a75abdae52809b(previous, value):
    return value

def _equal_a75abdae52809b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_597fa247313ac7():
    return None

def _copy_597fa247313ac7(value, deep=False):
    return value

def _store_597fa247313ac7(previous, value):
    return value

def _equal_597fa247313ac7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e73a625f139767():
    return None

def _copy_e73a625f139767(value, deep=False):
    return value

def _store_e73a625f139767(previous, value):
    return value

def _equal_e73a625f139767(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e1f0eac01b0e40():
    return None

def _copy_e1f0eac01b0e40(value, deep=False):
    return value

def _store_e1f0eac01b0e40(previous, value):
    return value

def _equal_e1f0eac01b0e40(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_de879ed23c0f1c():
    return None

def _copy_de879ed23c0f1c(value, deep=False):
    return value

def _store_de879ed23c0f1c(previous, value):
    return value

def _equal_de879ed23c0f1c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d09874aba3b86e():
    return None

def _copy_d09874aba3b86e(value, deep=False):
    return value

def _store_d09874aba3b86e(previous, value):
    return value

def _equal_d09874aba3b86e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3621e05e027233():
    return None

def _copy_3621e05e027233(value, deep=False):
    return value

def _store_3621e05e027233(previous, value):
    return value

def _equal_3621e05e027233(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6452d6f697a666():
    return None

def _copy_6452d6f697a666(value, deep=False):
    return value

def _store_6452d6f697a666(previous, value):
    return value

def _equal_6452d6f697a666(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_58fec3ae6561e1():
    return None

def _copy_58fec3ae6561e1(value, deep=False):
    return value

def _store_58fec3ae6561e1(previous, value):
    return value

def _equal_58fec3ae6561e1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a871b8c7548515():
    return None

def _copy_a871b8c7548515(value, deep=False):
    return value

def _store_a871b8c7548515(previous, value):
    return value

def _equal_a871b8c7548515(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5a52c0696b58c6():
    return None

def _copy_5a52c0696b58c6(value, deep=False):
    return value

def _store_5a52c0696b58c6(previous, value):
    return value

def _equal_5a52c0696b58c6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_253e173e348147():
    return None

def _copy_253e173e348147(value, deep=False):
    return value

def _store_253e173e348147(previous, value):
    return value

def _equal_253e173e348147(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7289176329eb70():
    return None

def _copy_7289176329eb70(value, deep=False):
    return value

def _store_7289176329eb70(previous, value):
    return value

def _equal_7289176329eb70(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_66d27c86a963d0():
    return None

def _copy_66d27c86a963d0(value, deep=False):
    return value

def _store_66d27c86a963d0(previous, value):
    return value

def _equal_66d27c86a963d0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3a0ccb377286ab():
    return None

def _copy_3a0ccb377286ab(value, deep=False):
    return value

def _store_3a0ccb377286ab(previous, value):
    return value

def _equal_3a0ccb377286ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_96bc45c6dde435():
    return None

def _copy_96bc45c6dde435(value, deep=False):
    return value

def _store_96bc45c6dde435(previous, value):
    return value

def _equal_96bc45c6dde435(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ec2cf89a43e38d():
    return None

def _copy_ec2cf89a43e38d(value, deep=False):
    return value

def _store_ec2cf89a43e38d(previous, value):
    return value

def _equal_ec2cf89a43e38d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7ae07c8a4134a3():
    return None

def _copy_7ae07c8a4134a3(value, deep=False):
    return value

def _store_7ae07c8a4134a3(previous, value):
    return value

def _equal_7ae07c8a4134a3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c09995ca414342():
    return None

def _copy_c09995ca414342(value, deep=False):
    return value

def _store_c09995ca414342(previous, value):
    return value

def _equal_c09995ca414342(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6d18f656d3740b():
    return None

def _copy_6d18f656d3740b(value, deep=False):
    return value

def _store_6d18f656d3740b(previous, value):
    return value

def _equal_6d18f656d3740b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f1331da17ce07d():
    return None

def _copy_f1331da17ce07d(value, deep=False):
    return value

def _store_f1331da17ce07d(previous, value):
    return value

def _equal_f1331da17ce07d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a6a12cb23647c9():
    return None

def _copy_a6a12cb23647c9(value, deep=False):
    return value

def _store_a6a12cb23647c9(previous, value):
    return value

def _equal_a6a12cb23647c9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d3d4d11de9a817():
    return None

def _copy_d3d4d11de9a817(value, deep=False):
    return value

def _store_d3d4d11de9a817(previous, value):
    return value

def _equal_d3d4d11de9a817(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f4137afef91912():
    return None

def _copy_f4137afef91912(value, deep=False):
    return value

def _store_f4137afef91912(previous, value):
    return value

def _equal_f4137afef91912(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aa1bee94f3f921():
    return None

def _copy_aa1bee94f3f921(value, deep=False):
    return value

def _store_aa1bee94f3f921(previous, value):
    return value

def _equal_aa1bee94f3f921(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_706e58b1615b73():
    return None

def _copy_706e58b1615b73(value, deep=False):
    return value

def _store_706e58b1615b73(previous, value):
    return value

def _equal_706e58b1615b73(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ed3b7400d2622f():
    return None

def _copy_ed3b7400d2622f(value, deep=False):
    return value

def _store_ed3b7400d2622f(previous, value):
    return value

def _equal_ed3b7400d2622f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9f5f740d1c3694():
    return None

def _copy_9f5f740d1c3694(value, deep=False):
    return value

def _store_9f5f740d1c3694(previous, value):
    return value

def _equal_9f5f740d1c3694(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b047e33b49bd73():
    return None

def _copy_b047e33b49bd73(value, deep=False):
    return value

def _store_b047e33b49bd73(previous, value):
    return value

def _equal_b047e33b49bd73(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5f5c7e49d35281():
    return None

def _copy_5f5c7e49d35281(value, deep=False):
    return value

def _store_5f5c7e49d35281(previous, value):
    return value

def _equal_5f5c7e49d35281(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fed4a33971f4e3():
    return None

def _copy_fed4a33971f4e3(value, deep=False):
    return value

def _store_fed4a33971f4e3(previous, value):
    return value

def _equal_fed4a33971f4e3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_71ce12c0839efd():
    return None

def _copy_71ce12c0839efd(value, deep=False):
    return value

def _store_71ce12c0839efd(previous, value):
    return value

def _equal_71ce12c0839efd(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_42b3ceaa30fe50():
    return None

def _copy_42b3ceaa30fe50(value, deep=False):
    return value

def _store_42b3ceaa30fe50(previous, value):
    return value

def _equal_42b3ceaa30fe50(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8b2ad64081ab45():
    return None

def _copy_8b2ad64081ab45(value, deep=False):
    return value

def _store_8b2ad64081ab45(previous, value):
    return value

def _equal_8b2ad64081ab45(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c0fe765405404f():
    return None

def _copy_c0fe765405404f(value, deep=False):
    return value

def _store_c0fe765405404f(previous, value):
    return value

def _equal_c0fe765405404f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5b6c84b009baf6():
    return None

def _copy_5b6c84b009baf6(value, deep=False):
    return value

def _store_5b6c84b009baf6(previous, value):
    return value

def _equal_5b6c84b009baf6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be05a013948675():
    return None

def _copy_be05a013948675(value, deep=False):
    return value

def _store_be05a013948675(previous, value):
    return value

def _equal_be05a013948675(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e9bba6e75920e6():
    return None

def _copy_e9bba6e75920e6(value, deep=False):
    return value

def _store_e9bba6e75920e6(previous, value):
    return value

def _equal_e9bba6e75920e6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2563c2a397c4ac():
    return None

def _copy_2563c2a397c4ac(value, deep=False):
    return value

def _store_2563c2a397c4ac(previous, value):
    return value

def _equal_2563c2a397c4ac(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8e6d7e610a2e53():
    return None

def _copy_8e6d7e610a2e53(value, deep=False):
    return value

def _store_8e6d7e610a2e53(previous, value):
    return value

def _equal_8e6d7e610a2e53(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fc56b53d185b1b():
    return None

def _copy_fc56b53d185b1b(value, deep=False):
    return value

def _store_fc56b53d185b1b(previous, value):
    return value

def _equal_fc56b53d185b1b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fea0e486f4c6c2():
    return None

def _copy_fea0e486f4c6c2(value, deep=False):
    return value

def _store_fea0e486f4c6c2(previous, value):
    return value

def _equal_fea0e486f4c6c2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ff012a782aa3bd():
    return None

def _copy_ff012a782aa3bd(value, deep=False):
    return value

def _store_ff012a782aa3bd(previous, value):
    return value

def _equal_ff012a782aa3bd(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e5bccb5ad3f953():
    return None

def _copy_e5bccb5ad3f953(value, deep=False):
    return value

def _store_e5bccb5ad3f953(previous, value):
    return value

def _equal_e5bccb5ad3f953(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_22f755e5ba31a7():
    return None

def _copy_22f755e5ba31a7(value, deep=False):
    return value

def _store_22f755e5ba31a7(previous, value):
    return value

def _equal_22f755e5ba31a7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dadbf39cb1744c():
    return None

def _copy_dadbf39cb1744c(value, deep=False):
    return value

def _store_dadbf39cb1744c(previous, value):
    return value

def _equal_dadbf39cb1744c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aa8d798bc31e1f():
    return None

def _copy_aa8d798bc31e1f(value, deep=False):
    return value

def _store_aa8d798bc31e1f(previous, value):
    return value

def _equal_aa8d798bc31e1f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6c19d240b11e40():
    return None

def _copy_6c19d240b11e40(value, deep=False):
    return value

def _store_6c19d240b11e40(previous, value):
    return value

def _equal_6c19d240b11e40(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d1bba3764bf7b2():
    return None

def _copy_d1bba3764bf7b2(value, deep=False):
    return value

def _store_d1bba3764bf7b2(previous, value):
    return value

def _equal_d1bba3764bf7b2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9d7f86906d0d9b():
    return None

def _copy_9d7f86906d0d9b(value, deep=False):
    return value

def _store_9d7f86906d0d9b(previous, value):
    return value

def _equal_9d7f86906d0d9b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a2ab1883645624():
    return None

def _copy_a2ab1883645624(value, deep=False):
    return value

def _store_a2ab1883645624(previous, value):
    return value

def _equal_a2ab1883645624(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_42cf1ce760a298():
    return None

def _copy_42cf1ce760a298(value, deep=False):
    return value

def _store_42cf1ce760a298(previous, value):
    return value

def _equal_42cf1ce760a298(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2e466fd984b370():
    return None

def _copy_2e466fd984b370(value, deep=False):
    return value

def _store_2e466fd984b370(previous, value):
    return value

def _equal_2e466fd984b370(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fe629b523e64b3():
    return None

def _copy_fe629b523e64b3(value, deep=False):
    return value

def _store_fe629b523e64b3(previous, value):
    return value

def _equal_fe629b523e64b3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_36db047ce8050f():
    return None

def _copy_36db047ce8050f(value, deep=False):
    return value

def _store_36db047ce8050f(previous, value):
    return value

def _equal_36db047ce8050f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bac2e91c7f2896():
    return None

def _copy_bac2e91c7f2896(value, deep=False):
    return value

def _store_bac2e91c7f2896(previous, value):
    return value

def _equal_bac2e91c7f2896(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e57fe5e0f19a09():
    return None

def _copy_e57fe5e0f19a09(value, deep=False):
    return value

def _store_e57fe5e0f19a09(previous, value):
    return value

def _equal_e57fe5e0f19a09(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5e824044f796e7():
    return None

def _copy_5e824044f796e7(value, deep=False):
    return value

def _store_5e824044f796e7(previous, value):
    return value

def _equal_5e824044f796e7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7eeb7044643acd():
    return None

def _copy_7eeb7044643acd(value, deep=False):
    return value

def _store_7eeb7044643acd(previous, value):
    return value

def _equal_7eeb7044643acd(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9539da83020735():
    return None

def _copy_9539da83020735(value, deep=False):
    return value

def _store_9539da83020735(previous, value):
    return value

def _equal_9539da83020735(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_797a568aa81c98():
    return None

def _copy_797a568aa81c98(value, deep=False):
    return value

def _store_797a568aa81c98(previous, value):
    return value

def _equal_797a568aa81c98(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1b70f491f92c94():
    return None

def _copy_1b70f491f92c94(value, deep=False):
    return value

def _store_1b70f491f92c94(previous, value):
    return value

def _equal_1b70f491f92c94(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1ef671c7ea2534():
    return None

def _copy_1ef671c7ea2534(value, deep=False):
    return value

def _store_1ef671c7ea2534(previous, value):
    return value

def _equal_1ef671c7ea2534(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5409ba47cf9ee4():
    return None

def _copy_5409ba47cf9ee4(value, deep=False):
    return value

def _store_5409ba47cf9ee4(previous, value):
    return value

def _equal_5409ba47cf9ee4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ba585c0168f5d6():
    return None

def _copy_ba585c0168f5d6(value, deep=False):
    return value

def _store_ba585c0168f5d6(previous, value):
    return value

def _equal_ba585c0168f5d6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e0f1bbb3fb6cd8():
    return None

def _copy_e0f1bbb3fb6cd8(value, deep=False):
    return value

def _store_e0f1bbb3fb6cd8(previous, value):
    return value

def _equal_e0f1bbb3fb6cd8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_eed61e6214e1e8():
    return None

def _copy_eed61e6214e1e8(value, deep=False):
    return value

def _store_eed61e6214e1e8(previous, value):
    return value

def _equal_eed61e6214e1e8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_238f9593c98ff9():
    return None

def _copy_238f9593c98ff9(value, deep=False):
    return value

def _store_238f9593c98ff9(previous, value):
    return value

def _equal_238f9593c98ff9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_62e34ea4e5f96a():
    return None

def _copy_62e34ea4e5f96a(value, deep=False):
    return value

def _store_62e34ea4e5f96a(previous, value):
    return value

def _equal_62e34ea4e5f96a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9a6503f2c94f7e():
    return None

def _copy_9a6503f2c94f7e(value, deep=False):
    return value

def _store_9a6503f2c94f7e(previous, value):
    return value

def _equal_9a6503f2c94f7e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_add92657cb4165():
    return None

def _copy_add92657cb4165(value, deep=False):
    return value

def _store_add92657cb4165(previous, value):
    return value

def _equal_add92657cb4165(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d342069ceb08bf():
    return None

def _copy_d342069ceb08bf(value, deep=False):
    return value

def _store_d342069ceb08bf(previous, value):
    return value

def _equal_d342069ceb08bf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f1ca25e7a6e0a6():
    return None

def _copy_f1ca25e7a6e0a6(value, deep=False):
    return value

def _store_f1ca25e7a6e0a6(previous, value):
    return value

def _equal_f1ca25e7a6e0a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a446f50c91a1a6():
    return None

def _copy_a446f50c91a1a6(value, deep=False):
    return value

def _store_a446f50c91a1a6(previous, value):
    return value

def _equal_a446f50c91a1a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_46b0d2e63ed320():
    return None

def _copy_46b0d2e63ed320(value, deep=False):
    return value

def _store_46b0d2e63ed320(previous, value):
    return value

def _equal_46b0d2e63ed320(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3e387ad30a1a05():
    return None

def _copy_3e387ad30a1a05(value, deep=False):
    return value

def _store_3e387ad30a1a05(previous, value):
    return value

def _equal_3e387ad30a1a05(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aeb60ac7e561b7():
    return None

def _copy_aeb60ac7e561b7(value, deep=False):
    return value

def _store_aeb60ac7e561b7(previous, value):
    return value

def _equal_aeb60ac7e561b7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_346c4371b88715():
    return None

def _copy_346c4371b88715(value, deep=False):
    return value

def _store_346c4371b88715(previous, value):
    return value

def _equal_346c4371b88715(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be596f1864d39b():
    return None

def _copy_be596f1864d39b(value, deep=False):
    return value

def _store_be596f1864d39b(previous, value):
    return value

def _equal_be596f1864d39b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a93c93cf73d69c():
    return None

def _copy_a93c93cf73d69c(value, deep=False):
    return value

def _store_a93c93cf73d69c(previous, value):
    return value

def _equal_a93c93cf73d69c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2803e92519e803():
    return None

def _copy_2803e92519e803(value, deep=False):
    return value

def _store_2803e92519e803(previous, value):
    return value

def _equal_2803e92519e803(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2f00db82a41ab():
    return None

def _copy_f2f00db82a41ab(value, deep=False):
    return value

def _store_f2f00db82a41ab(previous, value):
    return value

def _equal_f2f00db82a41ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6338865ee9f298():
    return None

def _copy_6338865ee9f298(value, deep=False):
    return value

def _store_6338865ee9f298(previous, value):
    return value

def _equal_6338865ee9f298(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6bfd1fe41c1dfb():
    return None

def _copy_6bfd1fe41c1dfb(value, deep=False):
    return value

def _store_6bfd1fe41c1dfb(previous, value):
    return value

def _equal_6bfd1fe41c1dfb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e8d5e65a1384c3():
    return None

def _copy_e8d5e65a1384c3(value, deep=False):
    return value

def _store_e8d5e65a1384c3(previous, value):
    return value

def _equal_e8d5e65a1384c3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64335ca40b48de():
    return None

def _copy_64335ca40b48de(value, deep=False):
    return value

def _store_64335ca40b48de(previous, value):
    return value

def _equal_64335ca40b48de(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64d9a8d015e518():
    return None

def _copy_64d9a8d015e518(value, deep=False):
    return value

def _store_64d9a8d015e518(previous, value):
    return value

def _equal_64d9a8d015e518(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8a76a1bd70f2c7():
    return None

def _copy_8a76a1bd70f2c7(value, deep=False):
    return value

def _store_8a76a1bd70f2c7(previous, value):
    return value

def _equal_8a76a1bd70f2c7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_270df70fcdffa4():
    return None

def _copy_270df70fcdffa4(value, deep=False):
    return value

def _store_270df70fcdffa4(previous, value):
    return value

def _equal_270df70fcdffa4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_96083a85c1e84c():
    return None

def _copy_96083a85c1e84c(value, deep=False):
    return value

def _store_96083a85c1e84c(previous, value):
    return value

def _equal_96083a85c1e84c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_162f7b7c11114a():
    return None

def _copy_162f7b7c11114a(value, deep=False):
    return value

def _store_162f7b7c11114a(previous, value):
    return value

def _equal_162f7b7c11114a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_404adf8866b4e6():
    return None

def _copy_404adf8866b4e6(value, deep=False):
    return value

def _store_404adf8866b4e6(previous, value):
    return value

def _equal_404adf8866b4e6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_27277b90e56328():
    return None

def _copy_27277b90e56328(value, deep=False):
    return value

def _store_27277b90e56328(previous, value):
    return value

def _equal_27277b90e56328(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5f41f3c6238d3d():
    return None

def _copy_5f41f3c6238d3d(value, deep=False):
    return value

def _store_5f41f3c6238d3d(previous, value):
    return value

def _equal_5f41f3c6238d3d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bdd9f7ddc394c0():
    return None

def _copy_bdd9f7ddc394c0(value, deep=False):
    return value

def _store_bdd9f7ddc394c0(previous, value):
    return value

def _equal_bdd9f7ddc394c0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c76ee546ce0d61():
    return None

def _copy_c76ee546ce0d61(value, deep=False):
    return value

def _store_c76ee546ce0d61(previous, value):
    return value

def _equal_c76ee546ce0d61(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d8f6697979a496():
    return None

def _copy_d8f6697979a496(value, deep=False):
    return value

def _store_d8f6697979a496(previous, value):
    return value

def _equal_d8f6697979a496(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2eda10b3f5e7f8():
    return None

def _copy_2eda10b3f5e7f8(value, deep=False):
    return value

def _store_2eda10b3f5e7f8(previous, value):
    return value

def _equal_2eda10b3f5e7f8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d3ccf15c18d46e():
    return None

def _copy_d3ccf15c18d46e(value, deep=False):
    return value

def _store_d3ccf15c18d46e(previous, value):
    return value

def _equal_d3ccf15c18d46e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8fdf6be40497f4():
    return None

def _copy_8fdf6be40497f4(value, deep=False):
    return value

def _store_8fdf6be40497f4(previous, value):
    return value

def _equal_8fdf6be40497f4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e030f4538560f3():
    return None

def _copy_e030f4538560f3(value, deep=False):
    return value

def _store_e030f4538560f3(previous, value):
    return value

def _equal_e030f4538560f3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_73edc9d30b7156():
    return None

def _copy_73edc9d30b7156(value, deep=False):
    return value

def _store_73edc9d30b7156(previous, value):
    return value

def _equal_73edc9d30b7156(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_23b06f490e6fa7():
    return None

def _copy_23b06f490e6fa7(value, deep=False):
    return value

def _store_23b06f490e6fa7(previous, value):
    return value

def _equal_23b06f490e6fa7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_101d3b099831ff():
    return None

def _copy_101d3b099831ff(value, deep=False):
    return value

def _store_101d3b099831ff(previous, value):
    return value

def _equal_101d3b099831ff(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1eb5d776b86817():
    return None

def _copy_1eb5d776b86817(value, deep=False):
    return value

def _store_1eb5d776b86817(previous, value):
    return value

def _equal_1eb5d776b86817(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cdd53cc1f84290():
    return None

def _copy_cdd53cc1f84290(value, deep=False):
    return value

def _store_cdd53cc1f84290(previous, value):
    return value

def _equal_cdd53cc1f84290(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_491ad11d29300c():
    return None

def _copy_491ad11d29300c(value, deep=False):
    return value

def _store_491ad11d29300c(previous, value):
    return value

def _equal_491ad11d29300c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_14d64c47cc97dc():
    return None

def _copy_14d64c47cc97dc(value, deep=False):
    return value

def _store_14d64c47cc97dc(previous, value):
    return value

def _equal_14d64c47cc97dc(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_475ff460d33171():
    return None

def _copy_475ff460d33171(value, deep=False):
    return value

def _store_475ff460d33171(previous, value):
    return value

def _equal_475ff460d33171(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d7b8aa4974515e():
    return None

def _copy_d7b8aa4974515e(value, deep=False):
    return value

def _store_d7b8aa4974515e(previous, value):
    return value

def _equal_d7b8aa4974515e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f22f6238980cd7():
    return None

def _copy_f22f6238980cd7(value, deep=False):
    return value

def _store_f22f6238980cd7(previous, value):
    return value

def _equal_f22f6238980cd7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_db84317adbf8b4():
    return None

def _copy_db84317adbf8b4(value, deep=False):
    return value

def _store_db84317adbf8b4(previous, value):
    return value

def _equal_db84317adbf8b4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9fc3ca1c33e034():
    return None

def _copy_9fc3ca1c33e034(value, deep=False):
    return value

def _store_9fc3ca1c33e034(previous, value):
    return value

def _equal_9fc3ca1c33e034(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5c67a6a7e1010b():
    return None

def _copy_5c67a6a7e1010b(value, deep=False):
    return value

def _store_5c67a6a7e1010b(previous, value):
    return value

def _equal_5c67a6a7e1010b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f21ac96533f0a7():
    return None

def _copy_f21ac96533f0a7(value, deep=False):
    return value

def _store_f21ac96533f0a7(previous, value):
    return value

def _equal_f21ac96533f0a7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6b22e45f2d4053():
    return None

def _copy_6b22e45f2d4053(value, deep=False):
    return value

def _store_6b22e45f2d4053(previous, value):
    return value

def _equal_6b22e45f2d4053(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a6c453af4b1e8d():
    return None

def _copy_a6c453af4b1e8d(value, deep=False):
    return value

def _store_a6c453af4b1e8d(previous, value):
    return value

def _equal_a6c453af4b1e8d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cc23250e3fd88d():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_c4c6dfa582008f())])

def _copy_cc23250e3fd88d(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep))])

def _store_cc23250e3fd88d(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    return previous

def _equal_cc23250e3fd88d(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get())

def _zero_c9b0a45e0cd3c2():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_1d34608f1d8389())])

def _copy_c9b0a45e0cd3c2(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_1d34608f1d8389(value.cells[1].get(), deep))])

def _store_c9b0a45e0cd3c2(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_1d34608f1d8389(previous.cells[1].value, values[1])
    return previous

def _equal_c9b0a45e0cd3c2(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_1d34608f1d8389(left.cells[1].get(), right.cells[1].get())

def _zero_59bba8900f9c0b():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_5e6d58727e6290())])

def _copy_59bba8900f9c0b(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_5e6d58727e6290(value.cells[1].get(), deep))])

def _store_59bba8900f9c0b(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_5e6d58727e6290(previous.cells[1].value, values[1])
    return previous

def _equal_59bba8900f9c0b(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_5e6d58727e6290(left.cells[1].get(), right.cells[1].get())

def _zero_8ce5779fc5d47c():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_012b4d87822b8c())])

def _copy_8ce5779fc5d47c(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_012b4d87822b8c(value.cells[1].get(), deep))])

def _store_8ce5779fc5d47c(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_012b4d87822b8c(previous.cells[1].value, values[1])
    return previous

def _equal_8ce5779fc5d47c(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_012b4d87822b8c(left.cells[1].get(), right.cells[1].get())

def _zero_511d978907357b():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_861a8aa42cc683())])

def _copy_511d978907357b(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_861a8aa42cc683(value.cells[1].get(), deep))])

def _store_511d978907357b(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_861a8aa42cc683(previous.cells[1].value, values[1])
    return previous

def _equal_511d978907357b(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_861a8aa42cc683(left.cells[1].get(), right.cells[1].get())

def _zero_5f2819dc29a564():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_4a30511a47b4eb())])

def _copy_5f2819dc29a564(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_4a30511a47b4eb(value.cells[1].get(), deep))])

def _store_5f2819dc29a564(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_4a30511a47b4eb(previous.cells[1].value, values[1])
    return previous

def _equal_5f2819dc29a564(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_4a30511a47b4eb(left.cells[1].get(), right.cells[1].get())

def _zero_1d34608f1d8389():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f())])

def _copy_1d34608f1d8389(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[4].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[5].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[6].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[7].get(), deep))])

def _store_1d34608f1d8389(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
    previous.cells[4].value = _store_c4c6dfa582008f(previous.cells[4].value, values[4])
    previous.cells[5].value = _store_c4c6dfa582008f(previous.cells[5].value, values[5])
    previous.cells[6].value = _store_c4c6dfa582008f(previous.cells[6].value, values[6])
    previous.cells[7].value = _store_c4c6dfa582008f(previous.cells[7].value, values[7])
    return previous

def _equal_1d34608f1d8389(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get()) and _equal_c4c6dfa582008f(left.cells[4].get(), right.cells[4].get()) and _equal_c4c6dfa582008f(left.cells[5].get(), right.cells[5].get()) and _equal_c4c6dfa582008f(left.cells[6].get(), right.cells[6].get()) and _equal_c4c6dfa582008f(left.cells[7].get(), right.cells[7].get())

def _zero_0720d546f4d087():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d()), _Cell(_zero_78fe137819865d())])

def _copy_0720d546f4d087(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[3].get(), deep))])

def _store_0720d546f4d087(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_78fe137819865d(previous.cells[3].value, values[3])
    return previous

def _equal_0720d546f4d087(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_78fe137819865d(left.cells[3].get(), right.cells[3].get())

def _zero_b90f778808a189():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d())])

def _copy_b90f778808a189(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep))])

def _store_b90f778808a189(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    return previous

def _equal_b90f778808a189(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get())

def _zero_49d0275804bcf7():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d())])

def _copy_49d0275804bcf7(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[1].get(), deep))])

def _store_49d0275804bcf7(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_78fe137819865d(previous.cells[1].value, values[1])
    return previous

def _equal_49d0275804bcf7(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_78fe137819865d(left.cells[1].get(), right.cells[1].get())

def _zero_e634e1e4fd6474():
    return _Tuple([_Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_c4c6dfa582008f())])

def _copy_e634e1e4fd6474(value, deep=False):
    return _Tuple([_Cell(_copy_d6d3d99f4428c1(value.cells[0].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[1].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])

def _store_e634e1e4fd6474(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_d6d3d99f4428c1(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_d6d3d99f4428c1(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_d6d3d99f4428c1(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
    return previous

def _equal_e634e1e4fd6474(left, right):
    return _equal_d6d3d99f4428c1(left.cells[0].get(), right.cells[0].get()) and _equal_d6d3d99f4428c1(left.cells[1].get(), right.cells[1].get()) and _equal_d6d3d99f4428c1(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())

def _zero_dacef83587d133():
    return _Tuple([_Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_286a965f7ec2aa()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_073f6ba6801047())])

def _copy_dacef83587d133(value, deep=False):
    return _Tuple([_Cell(_copy_d6d3d99f4428c1(value.cells[0].get(), deep)), _Cell(_copy_286a965f7ec2aa(value.cells[1].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[2].get(), deep)), _Cell(_copy_073f6ba6801047(value.cells[3].get(), deep))])

def _store_dacef83587d133(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_d6d3d99f4428c1(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_286a965f7ec2aa(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_d6d3d99f4428c1(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_073f6ba6801047(previous.cells[3].value, values[3])
    return previous

def _equal_dacef83587d133(left, right):
    return _equal_d6d3d99f4428c1(left.cells[0].get(), right.cells[0].get()) and _equal_286a965f7ec2aa(left.cells[1].get(), right.cells[1].get()) and _equal_d6d3d99f4428c1(left.cells[2].get(), right.cells[2].get()) and _equal_073f6ba6801047(left.cells[3].get(), right.cells[3].get())

def _zero_5e6d58727e6290():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_25eaeffadb79e2())])

def _copy_5e6d58727e6290(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep))])

def _store_5e6d58727e6290(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
    return previous

def _equal_5e6d58727e6290(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get())

def _zero_012b4d87822b8c():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_78fe137819865d()), _Cell(_zero_78fe137819865d()), _Cell(_zero_e2759b90c13537())])

def _copy_012b4d87822b8c(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[3].get(), deep)), _Cell(_copy_e2759b90c13537(value.cells[4].get(), deep))])

def _store_012b4d87822b8c(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_d6d3d99f4428c1(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_78fe137819865d(previous.cells[3].value, values[3])
    previous.cells[4].value = _store_e2759b90c13537(previous.cells[4].value, values[4])
    return previous

def _equal_012b4d87822b8c(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_d6d3d99f4428c1(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_78fe137819865d(left.cells[3].get(), right.cells[3].get()) and _equal_e2759b90c13537(left.cells[4].get(), right.cells[4].get())

def _zero_861a8aa42cc683():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_78fe137819865d())])

def _copy_861a8aa42cc683(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[1].get(), deep))])

def _store_861a8aa42cc683(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_78fe137819865d(previous.cells[1].value, values[1])
    return previous

def _equal_861a8aa42cc683(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_78fe137819865d(left.cells[1].get(), right.cells[1].get())

def _zero_4a30511a47b4eb():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_286a965f7ec2aa())])

def _copy_4a30511a47b4eb(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_286a965f7ec2aa(value.cells[1].get(), deep))])

def _store_4a30511a47b4eb(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_286a965f7ec2aa(previous.cells[1].value, values[1])
    return previous

def _equal_4a30511a47b4eb(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_286a965f7ec2aa(left.cells[1].get(), right.cells[1].get())

def _zero_59d4c2d33ff47b():
    return _Vector([], 0)

def _copy_59d4c2d33ff47b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_25eaeffadb79e2(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_59d4c2d33ff47b(previous, value):
    return value

def _equal_59d4c2d33ff47b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_25eaeffadb79e2(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8368d0f8083d83():
    return _Vector([], 0)

def _copy_8368d0f8083d83(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c4c6dfa582008f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8368d0f8083d83(previous, value):
    return value

def _equal_8368d0f8083d83(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c4c6dfa582008f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_28387ed48d2249():
    return _Vector([], 0)

def _copy_28387ed48d2249(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_7b93b434992665(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_28387ed48d2249(previous, value):
    return value

def _equal_28387ed48d2249(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_7b93b434992665(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3b54b4f98ba02f():
    return _Vector([], 0)

def _copy_3b54b4f98ba02f(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e18b50ad06c684(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3b54b4f98ba02f(previous, value):
    return value

def _equal_3b54b4f98ba02f(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e18b50ad06c684(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f6902bb8ab07f3():
    return _Vector([], 0)

def _copy_f6902bb8ab07f3(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_ed91b409e5b4e9(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_f6902bb8ab07f3(previous, value):
    return value

def _equal_f6902bb8ab07f3(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_ed91b409e5b4e9(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_64b4af1cf583c4():
    return _Vector([], 0)

def _copy_64b4af1cf583c4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_4a70b9ca1e02de(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_64b4af1cf583c4(previous, value):
    return value

def _equal_64b4af1cf583c4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_4a70b9ca1e02de(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_224850dbec98b7():
    return _Vector([], 0)

def _copy_224850dbec98b7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_45c604a1f57700(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_224850dbec98b7(previous, value):
    return value

def _equal_224850dbec98b7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_45c604a1f57700(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e2759b90c13537():
    return _Vector([], 0)

def _copy_e2759b90c13537(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_cf47aa713f0633(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e2759b90c13537(previous, value):
    return value

def _equal_e2759b90c13537(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_cf47aa713f0633(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ca9b03236a6da7():
    return _Vector([], 0)

def _copy_ca9b03236a6da7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2b3c5710eadecf(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ca9b03236a6da7(previous, value):
    return value

def _equal_ca9b03236a6da7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2b3c5710eadecf(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_c22fdb8210dfb3():
    return _Vector([], 0)

def _copy_c22fdb8210dfb3(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_89a6bfb55ac724(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_c22fdb8210dfb3(previous, value):
    return value

def _equal_c22fdb8210dfb3(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_89a6bfb55ac724(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_daaa2d225cab12():
    return _Vector([], 0)

def _copy_daaa2d225cab12(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_97ea5c2c70cb8d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_daaa2d225cab12(previous, value):
    return value

def _equal_daaa2d225cab12(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_97ea5c2c70cb8d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_c3fb704655f212():
    return _Vector([], 0)

def _copy_c3fb704655f212(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_78fe137819865d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_c3fb704655f212(previous, value):
    return value

def _equal_c3fb704655f212(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_78fe137819865d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_286a965f7ec2aa():
    return _Vector([], 0)

def _copy_286a965f7ec2aa(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f6594df3739460(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_286a965f7ec2aa(previous, value):
    return value

def _equal_286a965f7ec2aa(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f6594df3739460(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e9597c66ad539c():
    return _Vector([], 0)

def _copy_e9597c66ad539c(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_4cb3647a76e2ff(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e9597c66ad539c(previous, value):
    return value

def _equal_e9597c66ad539c(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_4cb3647a76e2ff(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_1539d5535cc01a():
    return _Vector([], 0)

def _copy_1539d5535cc01a(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2a162de3bcf52e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_1539d5535cc01a(previous, value):
    return value

def _equal_1539d5535cc01a(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2a162de3bcf52e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e714e243e66c20():
    return _Vector([], 0)

def _copy_e714e243e66c20(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a42bec0d051419(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e714e243e66c20(previous, value):
    return value

def _equal_e714e243e66c20(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a42bec0d051419(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_2c8c7e6f4b4ff8():
    return _Vector([], 0)

def _copy_2c8c7e6f4b4ff8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_0b5cb44981a973(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_2c8c7e6f4b4ff8(previous, value):
    return value

def _equal_2c8c7e6f4b4ff8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_0b5cb44981a973(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_18a688765bc384():
    return _Vector([], 0)

def _copy_18a688765bc384(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_689ea360522c27(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_18a688765bc384(previous, value):
    return value

def _equal_18a688765bc384(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_689ea360522c27(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_15303817e606aa():
    return _Vector([], 0)

def _copy_15303817e606aa(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6b7cf45a000a3e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_15303817e606aa(previous, value):
    return value

def _equal_15303817e606aa(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6b7cf45a000a3e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_2eee1970a1f905():
    return _Vector([], 0)

def _copy_2eee1970a1f905(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c4870fc2c68ee8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_2eee1970a1f905(previous, value):
    return value

def _equal_2eee1970a1f905(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c4870fc2c68ee8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_2500e5c14f6987():
    return _Vector([], 0)

def _copy_2500e5c14f6987(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_0df7593fec4b13(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_2500e5c14f6987(previous, value):
    return value

def _equal_2500e5c14f6987(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_0df7593fec4b13(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a05472c22a2e2b():
    return _Vector([], 0)

def _copy_a05472c22a2e2b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_38be4aff9faa67(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a05472c22a2e2b(previous, value):
    return value

def _equal_a05472c22a2e2b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_38be4aff9faa67(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_4981f9dcb8c05b():
    return _Vector([], 0)

def _copy_4981f9dcb8c05b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_4b33fc404c64ee(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_4981f9dcb8c05b(previous, value):
    return value

def _equal_4981f9dcb8c05b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_4b33fc404c64ee(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_23c4fb8676c394():
    return _Vector([], 0)

def _copy_23c4fb8676c394(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e1f0eac01b0e40(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_23c4fb8676c394(previous, value):
    return value

def _equal_23c4fb8676c394(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e1f0eac01b0e40(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6da1c7c9bff2e1():
    return _Vector([], 0)

def _copy_6da1c7c9bff2e1(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_de879ed23c0f1c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6da1c7c9bff2e1(previous, value):
    return value

def _equal_6da1c7c9bff2e1(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_de879ed23c0f1c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_25d6596de07cc9():
    return _Vector([], 0)

def _copy_25d6596de07cc9(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_5a52c0696b58c6(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_25d6596de07cc9(previous, value):
    return value

def _equal_25d6596de07cc9(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_5a52c0696b58c6(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_5337c442ca7889():
    return _Vector([], 0)

def _copy_5337c442ca7889(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_66d27c86a963d0(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_5337c442ca7889(previous, value):
    return value

def _equal_5337c442ca7889(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_66d27c86a963d0(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ea29536b396452():
    return _Vector([], 0)

def _copy_ea29536b396452(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_96bc45c6dde435(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ea29536b396452(previous, value):
    return value

def _equal_ea29536b396452(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_96bc45c6dde435(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_fd6eb25a4d3520():
    return _Vector([], 0)

def _copy_fd6eb25a4d3520(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_ec2cf89a43e38d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_fd6eb25a4d3520(previous, value):
    return value

def _equal_fd6eb25a4d3520(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_ec2cf89a43e38d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3b284393c95b35():
    return _Vector([], 0)

def _copy_3b284393c95b35(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6d18f656d3740b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3b284393c95b35(previous, value):
    return value

def _equal_3b284393c95b35(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6d18f656d3740b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3225897de18324():
    return _Vector([], 0)

def _copy_3225897de18324(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f4137afef91912(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3225897de18324(previous, value):
    return value

def _equal_3225897de18324(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f4137afef91912(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_dc79e1999455d4():
    return _Vector([], 0)

def _copy_dc79e1999455d4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_71ce12c0839efd(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_dc79e1999455d4(previous, value):
    return value

def _equal_dc79e1999455d4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_71ce12c0839efd(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_5a0a7ef9e070ee():
    return _Vector([], 0)

def _copy_5a0a7ef9e070ee(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_8b2ad64081ab45(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_5a0a7ef9e070ee(previous, value):
    return value

def _equal_5a0a7ef9e070ee(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_8b2ad64081ab45(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ec24b8da183cd7():
    return _Vector([], 0)

def _copy_ec24b8da183cd7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2563c2a397c4ac(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ec24b8da183cd7(previous, value):
    return value

def _equal_ec24b8da183cd7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2563c2a397c4ac(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_7f8c87a02e514a():
    return _Vector([], 0)

def _copy_7f8c87a02e514a(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_22f755e5ba31a7(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_7f8c87a02e514a(previous, value):
    return value

def _equal_7f8c87a02e514a(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_22f755e5ba31a7(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ce6e0950826bb4():
    return _Vector([], 0)

def _copy_ce6e0950826bb4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_9d7f86906d0d9b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ce6e0950826bb4(previous, value):
    return value

def _equal_ce6e0950826bb4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_9d7f86906d0d9b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_91af72ff730b78():
    return _Vector([], 0)

def _copy_91af72ff730b78(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_42cf1ce760a298(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_91af72ff730b78(previous, value):
    return value

def _equal_91af72ff730b78(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_42cf1ce760a298(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e75eded25907db():
    return _Vector([], 0)

def _copy_e75eded25907db(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2e466fd984b370(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e75eded25907db(previous, value):
    return value

def _equal_e75eded25907db(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2e466fd984b370(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_80367009e84d77():
    return _Vector([], 0)

def _copy_80367009e84d77(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_36db047ce8050f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_80367009e84d77(previous, value):
    return value

def _equal_80367009e84d77(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_36db047ce8050f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a7bf8e9fbe5f0c():
    return _Vector([], 0)

def _copy_a7bf8e9fbe5f0c(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_bac2e91c7f2896(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a7bf8e9fbe5f0c(previous, value):
    return value

def _equal_a7bf8e9fbe5f0c(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_bac2e91c7f2896(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ad89c3a548bda7():
    return _Vector([], 0)

def _copy_ad89c3a548bda7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e57fe5e0f19a09(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ad89c3a548bda7(previous, value):
    return value

def _equal_ad89c3a548bda7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e57fe5e0f19a09(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_df467f3c2ef5a1():
    return _Vector([], 0)

def _copy_df467f3c2ef5a1(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_5e824044f796e7(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_df467f3c2ef5a1(previous, value):
    return value

def _equal_df467f3c2ef5a1(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_5e824044f796e7(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_9ffd5af8beed6d():
    return _Vector([], 0)

def _copy_9ffd5af8beed6d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_7eeb7044643acd(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_9ffd5af8beed6d(previous, value):
    return value

def _equal_9ffd5af8beed6d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_7eeb7044643acd(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_51249ee70b2df8():
    return _Vector([], 0)

def _copy_51249ee70b2df8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_797a568aa81c98(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_51249ee70b2df8(previous, value):
    return value

def _equal_51249ee70b2df8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_797a568aa81c98(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_171013745dc178():
    return _Vector([], 0)

def _copy_171013745dc178(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1b70f491f92c94(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_171013745dc178(previous, value):
    return value

def _equal_171013745dc178(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1b70f491f92c94(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_fafe93e347d190():
    return _Vector([], 0)

def _copy_fafe93e347d190(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_238f9593c98ff9(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_fafe93e347d190(previous, value):
    return value

def _equal_fafe93e347d190(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_238f9593c98ff9(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_621e6ee06874b6():
    return _Vector([], 0)

def _copy_621e6ee06874b6(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_9a6503f2c94f7e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_621e6ee06874b6(previous, value):
    return value

def _equal_621e6ee06874b6(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_9a6503f2c94f7e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_12f6919229f4c1():
    return _Vector([], 0)

def _copy_12f6919229f4c1(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_be596f1864d39b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_12f6919229f4c1(previous, value):
    return value

def _equal_12f6919229f4c1(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_be596f1864d39b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_293e61ae6c5c9d():
    return None

def _copy_293e61ae6c5c9d(value, deep=False):
    return value

def _store_293e61ae6c5c9d(previous, value):
    return value

def _equal_293e61ae6c5c9d(left, right):
    return left == right

def _zero_2f82f3e4ab044b():
    return None

def _copy_2f82f3e4ab044b(value, deep=False):
    return value

def _store_2f82f3e4ab044b(previous, value):
    return value

def _equal_2f82f3e4ab044b(left, right):
    return left == right

def _zero_6ef9e0b80b5bbc():
    return None

def _copy_6ef9e0b80b5bbc(value, deep=False):
    return value

def _store_6ef9e0b80b5bbc(previous, value):
    return value

def _equal_6ef9e0b80b5bbc(left, right):
    return left == right

def _zero_472e7f17ffd688():
    return None

def _copy_472e7f17ffd688(value, deep=False):
    return value

def _store_472e7f17ffd688(previous, value):
    return value

def _equal_472e7f17ffd688(left, right):
    return left == right

def _zero_d65277b1dd5947():
    return None

def _copy_d65277b1dd5947(value, deep=False):
    return value

def _store_d65277b1dd5947(previous, value):
    return value

def _equal_d65277b1dd5947(left, right):
    return left == right

def _zero_1538988f69ca92():
    return None

def _copy_1538988f69ca92(value, deep=False):
    return value

def _store_1538988f69ca92(previous, value):
    return value

def _equal_1538988f69ca92(left, right):
    return left == right

def _zero_41975db9632742():
    return None

def _copy_41975db9632742(value, deep=False):
    return value

def _store_41975db9632742(previous, value):
    return value

def _equal_41975db9632742(left, right):
    return left == right

def _zero_91caee50cb5dc0():
    return None

def _copy_91caee50cb5dc0(value, deep=False):
    return value

def _store_91caee50cb5dc0(previous, value):
    return value

def _equal_91caee50cb5dc0(left, right):
    return left == right

def _zero_4c4a52850c02bb():
    return None

def _copy_4c4a52850c02bb(value, deep=False):
    return value

def _store_4c4a52850c02bb(previous, value):
    return value

def _equal_4c4a52850c02bb(left, right):
    return left == right

def _zero_d0f97d9c50ca33():
    return None

def _copy_d0f97d9c50ca33(value, deep=False):
    return value

def _store_d0f97d9c50ca33(previous, value):
    return value

def _equal_d0f97d9c50ca33(left, right):
    return left == right

def _zero_e1cd21400ce761():
    return None

def _copy_e1cd21400ce761(value, deep=False):
    return value

def _store_e1cd21400ce761(previous, value):
    return value

def _equal_e1cd21400ce761(left, right):
    return left == right

def _zero_a8bbf37c0d2d89():
    return None

def _copy_a8bbf37c0d2d89(value, deep=False):
    return value

def _store_a8bbf37c0d2d89(previous, value):
    return value

def _equal_a8bbf37c0d2d89(left, right):
    return left == right

def _zero_91f91e3c3b5d58():
    return None

def _copy_91f91e3c3b5d58(value, deep=False):
    return value

def _store_91f91e3c3b5d58(previous, value):
    return value

def _equal_91f91e3c3b5d58(left, right):
    return left == right

def _zero_876a7dd740b1b2():
    return None

def _copy_876a7dd740b1b2(value, deep=False):
    return value

def _store_876a7dd740b1b2(previous, value):
    return value

def _equal_876a7dd740b1b2(left, right):
    return left == right

def _zero_4fa3f34ef6b247():
    return None

def _copy_4fa3f34ef6b247(value, deep=False):
    return value

def _store_4fa3f34ef6b247(previous, value):
    return value

def _equal_4fa3f34ef6b247(left, right):
    return left == right

def _zero_9490195b316401():
    return None

def _copy_9490195b316401(value, deep=False):
    return value

def _store_9490195b316401(previous, value):
    return value

def _equal_9490195b316401(left, right):
    return left == right

def _zero_ba9e381d8d1782():
    return None

def _copy_ba9e381d8d1782(value, deep=False):
    return value

def _store_ba9e381d8d1782(previous, value):
    return value

def _equal_ba9e381d8d1782(left, right):
    return left == right
