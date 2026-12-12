# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373335333739366436323666366335663331333033353339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_hasDescription_7f72b7d203(self):
        return self._cell(0)

    @property
    def _slot_description_c9046f7a37(self):
        return self._cell(1)

    @property
    def _slot_bucketHash_52b679c3f7(self):
        return self._cell(2)

    @property
    def _slot_registered_b1a9e56110(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73346137333435373836353633373537343639366636653533363336663730363535663331333433343338"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(0)

class Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334663632366136353633373435663332333433303333"
    __slots__ = ('_string_slots',)

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12]
        self._addressed = 0

    @property
    def _slot_proto_1cafa6d851(self):
        return self._cell(0)

    @property
    def _slot_prototypeBoundary_839cc0b83d(self):
        return self._cell(1)

    @property
    def _slot_constructBoundary_e57af7c192(self):
        return self._cell(2)

    @property
    def _slot_props_b264807709(self):
        return self._cell(3)

    @property
    def _slot_propertyIndex_f607f04372(self):
        return self._cell(4)

    @property
    def _slot_internal_3bed2cb3a3(self):
        return self._cell(5)

    @property
    def _slot_speciesGetter_5c04b962e2(self):
        return self._cell(6)

    @property
    def _slot_builtinTag_a4d5228a12(self):
        return self._cell(7)

    @property
    def _slot_extensible_7321eae954(self):
        return self._cell(8)

    @property
    def _slot_uncloneable_868eba07fa(self):
        return self._cell(9)

    @property
    def _slot_propertyBoundary_36349da95f(self):
        return self._cell(10)

    @property
    def _slot_unprovedProperties_3bca1bc251(self):
        return self._cell(11)

    @property
    def _slot_boundarySymbolKeys_8f58f5ffbd(self):
        return self._cell(12)

class Type_t2p_rt_core_ts_Property_3144____a80919f1a4(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733530373236663730363537323734373935663333333133343334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_getter_d665a09c95(self):
        return self._cell(2)

    @property
    def _slot_setter_bab6f4cdfe(self):
        return self._cell(3)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(4)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(5)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(6)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(7)

    @property
    def _slot_unimplemented_05aca9d6bb(self):
        return self._cell(8)

class Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733343137323732363137393533363836313730363535663336333733303332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(0)

    @property
    def _slot_packed_88cb8a087b(self):
        return self._cell(1)

    @property
    def _slot_frozen_ffb304816a(self):
        return self._cell(2)

    @property
    def _slot_sealed_c9d0036bed(self):
        return self._cell(3)

    @property
    def _slot_lengthWritable_55b3334cb0(self):
        return self._cell(4)

class Type_t2p_rt_core_ts_JsDateState_6827____5574424a25(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334343631373436353533373436313734363535663336333833323337"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_time_336074805f(self):
        return self._cell(0)

class Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353037323666373837393533373436313734363535663336333833373333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(1)

    @property
    def _slot_active_9687961165(self):
        return self._cell(2)

    @property
    def _slot_callable_c15849ab11(self):
        return self._cell(3)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(4)

class Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733346536313664363537333730363136333635343236393665363436393665363735663337333133303334"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_read_3316348dba(self):
        return self._cell(1)

    @property
    def _slot_initialized_19559f1ac8(self):
        return self._cell(2)

class Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733343137323637373536643635366537343431366336393631373335663337333233313330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_read_3316348dba(self):
        return self._cell(1)

    @property
    def _slot_write_10fd874b68(self):
        return self._cell(2)

    @property
    def _slot_active_9687961165(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353037323666366436393733363535663337333533313337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_fulfilled_6030ced8c6(self):
        return self._cell(2)

    @property
    def _slot_rejected_20cd938a2e(self):
        return self._cell(3)

    @property
    def _slot_handled_4e724e52bb(self):
        return self._cell(4)

    @property
    def _slot_rejectionIndex_1ce844b66e(self):
        return self._cell(5)

class Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334393734363537323631373436393666366535663337333833313339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(1)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733343237353639366337343639366534393734363537323631373436393666366535663337333933323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(1)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73346137333435366537353664363537323631373436393666366535663338333133303339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(1)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(2)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334343635373337343732373536333734373537323635356633313330333833393338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_iterator_ef9baedff2(self):
        return self._cell(0)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(1)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733532363536373435373837303530373236663637373236313664356633313331333233303335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(1)

    @property
    def _slot_registers_58e59b575b(self):
        return self._cell(2)

    @property
    def _slot_unicode_2fcf76a4c3(self):
        return self._cell(3)

    @property
    def _slot_ignoreCase_d2f0185bff(self):
        return self._cell(4)

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(5)

class Type_t2p_rt_core_ts_Entries_11580____7c46eda274(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733435366537343732363936353733356633313331333533383330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(0)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

    @property
    def _slot_size_ccdcbe846f(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733464366636343735366336353436373536653633373436393666366535363631366337353635356633363330333033333332"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_SymbolRegistryEntry_88393_3d957ebd2b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733533373936643632366636633532363536373639373337343732373934353665373437323739356633383338333333393333"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_RegExpHooks_111251____c05c55d755(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73353236353637343537383730343836663666366237333566333133313331333233353331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_make_d05aa2a15f(self):
        return self._cell(0)

    @property
    def _slot_match_4945a70fa7(self):
        return self._cell(1)

    @property
    def _slot_matchAll_82d3031153(self):
        return self._cell(2)

    @property
    def _slot_search_2419329067(self):
        return self._cell(3)

    @property
    def _slot_replace_7ab3778776(self):
        return self._cell(4)

    @property
    def _slot_split_ad1a64057f(self):
        return self._cell(5)

class Type_t2p_rt_core_ts_ProxyRevocation_176791____4e114f5444(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733530373236663738373935323635373636663633363137343639366636653566333133373336333733393331"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_proxy_1241936d4d(self):
        return self._cell(0)

class Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353736353631366235333734366637323631363736353566333233303332333033373339"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_objects_e4cd302972(self):
        return self._cell(0)

    @property
    def _slot_symbols_1ea50a8caf(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353636313663373536353566333633383330"
    __slots__ = ()
Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0 = Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(0, ())
Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1 = Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(1, ())

class Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334353732373236663732343636313633373436663732373935663331333833363333"
    __slots__ = ()
Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0 = Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(0, ())

class Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73353037323666373036353732373437393439366536343635373835663332333733343338"
    __slots__ = ()
Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa._empty_0 = Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(0, ())

class Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733439366537343635373236653631366335663333333333353337"
    __slots__ = ()
