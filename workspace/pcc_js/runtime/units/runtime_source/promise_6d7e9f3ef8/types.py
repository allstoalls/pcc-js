# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_RecordFields):
    "Source record: t2p_u7432705f72745f70726f6d6973655f7473_s50726f6d6973654361706162696c6974795f31303636"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_promise_3513d9452a(self):
        return self._cell(0)

    @property
    def _slot_resolve_fdf09cdfc2(self):
        return self._cell(1)

    @property
    def _slot_reject_084e990a49(self):
        return self._cell(2)

class Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(_RecordFields):
    "Source record: t2p_u7432705f72745f70726f6d6973655f7473_s5265736f6c76654c6f636b5f31313535"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(0)

class Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(_RecordFields):
    "Source record: t2p_u7432705f72745f70726f6d6973655f7473_s52656d61696e696e675f31313935"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(0)

class Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(_RecordFields):
    "Source record: t2p_u7432705f72745f70726f6d6973655f7473_s486f737450726f6d69736550726f70657274795f31323930"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

    @property
    def _slot_get_2998b3232d(self):
        return self._cell(3)

    @property
    def _slot_set_6ee0eb490f(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)
