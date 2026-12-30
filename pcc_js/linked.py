"""Call functions in an installed, linked JavaScript composition.

A parent can inspect an original export before starting the document.
Only symbols from the composition's own modules are eligible. All calls
in a scope use the same runtime, module state and object roots.
"""
from contextlib import contextmanager, ExitStack
from importlib import import_module
import json
from pathlib import Path
import re


def _symbols(package):
    module = import_module(package)
    directory = Path(module.__file__).resolve().parent
    from .runtime._support import _DIRECT_ABI
    link = json.loads((directory / '_link.json').read_bytes())
    if (link.get('schema') != 'direct-python-link-v3' or link.get('package') != package
            or link.get('runtime_owner') != 'pcc_js.runtime' or link.get('abi_sha256') != _DIRECT_ABI
            or link.get('boxed_parameters') is not True or link.get('stack_roots')):
        raise ImportError('A matching linked runtime with registered roots is required')
    linked = {(s['python_module'], s['python_name']) for s in link['symbols']}
    index = {}
    for row in json.loads((directory / '_source_map.json').read_bytes())['symbols']:
        key = row['python_module'], row['python_name']
        if key not in linked or not key[0].startswith(package + '.units.'):
            continue
        name = re.sub(r'_[0-9]+$', '', row['symbol'])
        index.setdefault(name, []).append((row['source_file'], row['unit'], key))
    return index


class LinkedCalls:
    """An ephemeral set of bindings to a single execution context."""

    def __init__(self, state, roots):
        self.state = state
        self._roots = roots
        self._maps = {}
        self._targets = {}

    def function(self, package, source, name, *, role=None):
        self.state._require_open()
        selection = (package, source, name, role)
        if selection not in self._targets:
            if package not in self._maps:
                self._maps[package] = _symbols(package)
            matches = [target for path, unit, target in self._maps[package].get(name, ())
                       if path.endswith('/' + source) and (role is None or role in unit.split('_'))]
            if len(matches) != 1:
                raise LookupError(f'Expected one linked declaration for {source}/{name}')
            module, attr = matches[0]
            target = getattr(import_module(module), attr)
            if not callable(target):
                raise TypeError('Expected a linked function')
            self._targets[selection] = target
        return self._targets[selection]

    def call(self, package, source, name, *values, role=None):
        from .runtime._support import _Cell
        fn = self.function(package, source, name, role=role)
        return self._roots.keep(fn(self.state, *(_Cell(value) for value in values)))

    def core(self, name, *values):
        return self.call('pcc_js.runtime', 'runtime/js/core.ts', name, *values)

    def arguments(self, values):
        """Build a live reference to a vector of JavaScript values."""
        from .runtime._support import _Cell, _Vector
        self.state._require_open()
        items = [_Cell(value) for value in values]
        return _Cell(_Vector(items, len(items)))

    def invoke(self, package, source, name, *values, role=None):
        """Invoke a capture-free declaration with the original arguments vector."""
        empty = self.core('jsUndefined')
        return self.call(package, source, name, empty, self.arguments(values), empty, *values, role=role)

    def handle(self, action):
        """Keep a native callable alive for this context. Clones retain its identity."""
        from .runtime._support import _Function
        self.state._require_open()
        if not callable(action):
            raise TypeError('Expected a host callback')

        def invoke(*args):
            self.state._require_open()
            return action(*args)

        handle = _Function(id(invoke), invoke, lambda: handle, id(invoke))
        return self._roots.keep(handle)

    def callback(self, name, arity, action):
        """Wrap a receiver-independent host callback as a JavaScript function."""
        if not callable(action) or type(arity) is not int or arity < 0:
            raise TypeError('Expected a host callback and a nonnegative arity')

        def invoke(_receiver, arguments):
            return action(*(cell.get() for cell in arguments.get().cells))

        return self.core('jsFunctionWithArity', name, float(arity), self.handle(invoke))

    def array(self, values):
        return self.core('jsArrayNew', self.arguments(values))

    def object(self, **properties):
        result = self.core('jsObjectNew')
        for name, value in properties.items():
            self.core('jsDefine', result, name, value)
        return result


@contextmanager
def linked_calls(*, entry_mode=False):
    """Own a fresh runtime and dispose its roots on every exit path."""
    from .runtime import Program
    from .runtime._support import _Context
    with ExitStack() as stack:
        state = _Context(entry_mode=entry_mode)
        stack.callback(state.close)
        Program(state)
        roots = stack.enter_context(state._heap.frame(state, ()))
        yield LinkedCalls(state, roots)
