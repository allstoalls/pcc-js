"""Exercise live module bindings with and without the generated checks."""
import json
from importlib import import_module
from pathlib import Path
import unittest

from pcc_js import runtime
from pcc_js.runtime._support import _Cell, _Context, PortableFault


def symbols():
    result = {}
    source = json.loads(Path(runtime.__file__).with_name('_source_map.json').read_bytes())
    for row in source['symbols']:
        name = row['symbol'].rsplit('_', 1)[0]
        if name in ('JsValue', 'jsModuleCell', 'jsModuleInitialize', 'jsModuleReadNamed',
                    'jsAsyncWriteCell') and row['unit'] in ('t2p_rt_core_ts', 't2p_rt_module_ts',
                                                           't2p_rt_async_ts'):
            result[name] = getattr(import_module(row['python_module']), row['python_name'])
    return result


ops = symbols()


class ModuleCells(unittest.TestCase):
    def test_aliases_copies_and_reinitialization(self):
        for force in (False, True):
            ctx = _Context(False)
            ctx._heap.force_collection = force

            def call(name, *args):
                return ops[name](ctx, *map(_Cell, args))

            cell = call('jsModuleCell', 'export', True)
            other = call('jsModuleCell', 'export', True)
            alias = _Cell(cell)
            self.assertIsNot(cell, other)
            self.assertFalse(cell.get()._read(1))
            source = ops['JsValue'](4, ('first',))
            self.assertIsNone(call('jsModuleInitialize', cell, source))
            source.cells[0].value = 'changed'
            readback = call('jsModuleReadNamed', alias.get(), 'import')
            self.assertEqual(readback._read(0), 'first')
            readback.cells[0].value = 'changed'
            self.assertEqual(call('jsModuleReadNamed', cell, 'import')._read(0), 'first')
            location = cell.get()._cell(0)
            field = location.get().cells[0]
            self.assertIsNone(call('jsAsyncWriteCell', cell, ops['JsValue'](4, ('second',))))
            self.assertIs(cell.get()._cell(0), location)
            self.assertEqual(field.get(), 'second')
            with self.assertRaises(PortableFault):
                call('jsModuleInitialize', cell, source)
            self.assertEqual(call('jsModuleReadNamed', alias.get(), 'import')._read(0), 'second')
            self.assertFalse(other.get()._read(1))
            self.assertFalse(ctx._heap.frames)

    def test_invalid_bindings_defer_without_mutating(self):
        from pcc_js.runtime import _module_cells
        for mutable in (True, False):
            cell = _module_cells.module_cell(_Cell('export'), _Cell(mutable))
            missing = _Cell(None, False)
            self.assertIsNone(_module_cells.read_named(_Cell(cell), missing))
            self.assertIsNone(_module_cells.write(_Cell(cell), missing))
            self.assertFalse(cell.get()._read(1))
            if not mutable:
                value = _Cell(ops['JsValue'](3, (1.0,)))
                self.assertTrue(_module_cells.initialize(_Cell(cell), value))
                self.assertIsNone(_module_cells.write(_Cell(cell), missing))
                self.assertIsNone(_module_cells.initialize(_Cell(cell), value))
                self.assertEqual(cell.get()._read(0)._read(0), 1.0)


if __name__ == '__main__':
    unittest.main()
