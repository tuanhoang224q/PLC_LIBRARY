"""ST subset parser. Syntax source: 746a3f0dfafc, PDF 1-6.
Additional design without a source: AST, diagnostics, limits, and flow analysis.
"""
from dataclasses import dataclass, field
from pathlib import Path
import argparse
import math
import re
import sys

NUM = {'INT', 'DINT', 'LINT', 'WORD', 'REAL'}
TYPES = NUM | {'BOOL', 'TIME'}
FB = {
    'TON': ({'IN': 'BOOL', 'PT': 'TIME'}, {'Q': 'BOOL', 'ET': 'TIME'}),
    'TOF': ({'IN': 'BOOL', 'PT': 'TIME'}, {'Q': 'BOOL', 'ET': 'TIME'}),
    'TP': ({'IN': 'BOOL', 'PT': 'TIME'}, {'Q': 'BOOL', 'ET': 'TIME'}),
    'CTU': ({'CU': 'BOOL', 'RESET': 'BOOL', 'PV': 'WORD'}, {'Q': 'BOOL', 'CV': 'WORD'}),
    'CTD': ({'CD': 'BOOL', 'LOAD': 'BOOL', 'PV': 'WORD'}, {'Q': 'BOOL', 'CV': 'WORD'}),
    'R_TRIG': ({'CLK': 'BOOL'}, {'Q': 'BOOL'}),
    'F_TRIG': ({'CLK': 'BOOL'}, {'Q': 'BOOL'}),
}
BLOCKS = {'VAR', 'VAR_INPUT', 'VAR_OUTPUT', 'VAR_GLOBAL', 'VAR_TEMP'}
PREC = {'OR': 1, 'XOR': 2, 'AND': 3, '&': 3, '=': 4, '<>': 4,
        '<': 5, '>': 5, '<=': 5, '>=': 5, '+': 6, '-': 6,
        '*': 7, '/': 7, 'MOD': 7, '**': 9}
NUMBER = r'(?:\d+(?:\.(?!\.)\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
TOKEN = re.compile(
    r'(?P<space>\s+)|(?P<line>//[^\n]*)|(?P<comment>\(\*.*?\*\))|'
    r'(?P<time>(?:TIME|T)#[0-9][0-9a-z_.]*)|'
    r'(?P<typed>(?:BOOL|INT|DINT|LINT|WORD|REAL)#[+-]?(?:TRUE|FALSE|' + NUMBER + r'))|'
    r'(?P<address>%[IQM][XBWDL]?[0-9]+(?:\.[0-9]+)?)|'
    r'(?P<number>' + NUMBER + r')|(?P<id>[A-Z_][A-Z_0-9]*)|'
    r'(?P<op>:=|=>|\*\*|<=|>=|<>|\.\.|[;:,.()+*/<>=&-])',
    re.I | re.S)
RESERVED = BLOCKS | set(PREC) | {'PROGRAM','END_PROGRAM','FUNCTION_BLOCK','END_FUNCTION_BLOCK',
    'END_VAR','IF','THEN','ELSIF','ELSE','END_IF','CASE','OF','END_CASE','FOR','TO','BY',
    'DO','END_FOR','WHILE','END_WHILE','REPEAT','UNTIL','END_REPEAT','RETURN','EXIT',
    'AT','CONSTANT','RETAIN','NON_RETAIN','NOT','TRUE','FALSE'} | TYPES | set(FB)


@dataclass
class Token:
    text: str
    line: int
    col: int
    kind: str = ''
    @property
    def key(self):
        return self.text.upper()


class STError(ValueError):
    def __init__(self, code, token, message, source):
        lines = source.splitlines()
        excerpt = lines[token.line - 1] if token.line <= len(lines) else ''
        self.diagnostic = {'code': code, 'line': token.line, 'column': token.col,
                           'message': message, 'excerpt': excerpt}
        super().__init__(f'{code} {token.line}:{token.col}: {message}\n{excerpt}')


@dataclass
class Node:
    kind: str
    token: Token
    args: tuple = ()
    typ: str = ''


@dataclass
class Symbol:
    token: Token
    typ: str
    block: str
    constant: bool
    address: str | None
    initial: Node | None


@dataclass
class Parsed:
    source: str
    name: str
    symbols: dict = field(default_factory=dict)
    body: list = field(default_factory=list)
    warnings: list = field(default_factory=list)


def lex(source):
    tokens = []
    pos, line, col = 0, 1, 1
    while pos < len(source):
        m = TOKEN.match(source, pos)
        if not m or (source.startswith('(*', pos) and m.lastgroup != 'comment'):
            raise STError('LEX', Token(source[pos], line, col), 'Invalid character or comment.', source)
        value = m[0]
        if m.lastgroup not in {'space','line','comment'}:
            tokens.append(Token(value, line, col, m.lastgroup))
        n = value.count('\n')
        line += n
        col = len(value.rsplit('\n', 1)[-1]) + 1 if n else col + len(value)
        pos = m.end()
    tokens.append(Token('<EOF>', line, col, 'eof'))
    return tokens


def literal(t, source):
    text = t.key
    typ = ''
    try:
        if t.kind == 'time':
            raw = text.split('#')[1].replace('_', '')
            parts = list(re.finditer(r'(\d+(?:\.\d+)?)(MS|D|H|M|S)', raw))
            if ''.join(p[0] for p in parts) != raw or not parts:
                raise ValueError()
            value = sum(float(p[1]) * {'D':86400000,'H':3600000,'M':60000,'S':1000,'MS':1}[p[2]] for p in parts)
            if not value.is_integer() or not 0 <= value <= 2**32-1:
                raise ValueError()
            return Node('literal', t, (int(value),), 'TIME')
        if '#' in text:
            typ, text = text.split('#')
        if text in {'TRUE','FALSE'}:
            if typ not in {'','BOOL'}: raise ValueError()
            return Node('literal', t, (text == 'TRUE',), 'BOOL')
        if typ == 'BOOL': raise ValueError()
        if typ == 'REAL' or any(c in text for c in '.E'):
            value = float(text)
            if typ not in {'','REAL'} or not math.isfinite(value) or abs(value) > 3.4028234663852886e38:
                raise ValueError()
            return Node('literal', t, (value,), 'REAL')
        value = int(text)
        typ = typ or ('INT' if -32768 <= value <= 32767 else 'DINT' if -2**31 <= value < 2**31 else 'LINT')
        low, high = {'INT':(-2**15,2**15-1),'DINT':(-2**31,2**31-1),'LINT':(-2**63,2**63-1),'WORD':(0,65535)}[typ]
        if not low <= value <= high: raise ValueError()
        return Node('literal', t, (value,), typ)
    except (ValueError, OverflowError, KeyError):
        raise STError('LITERAL', t, 'Invalid literal or value outside the type range.', source) from None


class Parser:
    def __init__(self, source):
        self.source = source
        self.tokens = lex(source)
        self.i = 0

    @property
    def t(self):
        return self.tokens[self.i]

    def error(self, msg, code='SYNTAX'):
        raise STError(code, self.t, msg, self.source)

    def take(self):
        t = self.t
        if t.kind != 'eof': self.i += 1
        return t

    def accept(self, key):
        if self.t.key == key: return self.take()

    def need(self, key):
        t = self.accept(key)
        if t is None: self.error(f'Expected {key}, got {self.t.text}.')
        return t

    def ident(self):
        if self.t.kind != 'id' or self.t.key in RESERVED:
            self.error('Expected an identifier.')
        return self.take()

    def parse(self):
        name = 'MAIN'
        wrapped = bool(self.accept('PROGRAM'))
        if wrapped:
            name = self.ident().text
            self.accept(';')
        elif self.t.key == 'FUNCTION_BLOCK':
            self.error('FUNCTION_BLOCK definitions are not supported.', 'UNSUPPORTED')
        result = Parsed(self.source, name)
        while self.t.key in BLOCKS:
            block = self.take().key
            const = bool(self.accept('CONSTANT'))
            while self.t.key != 'END_VAR':
                names = [self.ident()]
                while self.accept(','): names.append(self.ident())
                address = None
                if self.accept('AT'):
                    if self.t.kind != 'address': self.error('Invalid AT address.')
                    address = self.take().key
                    if len(names) != 1: self.error('AT requires exactly one variable.')
                self.need(':')
                typ = self.take().key
                if typ not in TYPES and typ not in FB: self.error('Unsupported data type.', 'TYPE')
                initial = self.expr() if self.accept(':=') else None
                self.need(';')
                for n in names:
                    if n.key in result.symbols: raise STError('DUPLICATE', n, 'Duplicate variable name.', self.source)
                    result.symbols[n.key] = Symbol(n, typ, block, const, address, initial)
            self.need('END_VAR')
            self.accept(';')
        result.body = self.body({'END_PROGRAM','<EOF>'})
        if wrapped:
            self.need('END_PROGRAM')
            self.accept(';')
        self.need('<EOF>')
        Semantic(result).run()
        return result

    def expr(self, minimum=1):
        t = self.take()
        if t.key in {'NOT','+','-'}:
            # DINT minimum and INT minimum may be written without type prefix.
            if (t.key == '-' and self.t.kind == 'number' and self.t.text.isdigit()
                    and self.tokens[self.i+1].key != '**'):
                n = self.take()
                left = literal(Token('-'+n.text, t.line, t.col, 'number'), self.source)
            else:
                left = Node('unary', t, (self.expr(8),))
        elif t.key == '(':
            left = self.expr()
            self.need(')')
        elif t.kind in {'number','typed','time'} or t.key in {'TRUE','FALSE'}:
            left = literal(t, self.source)
        elif t.kind == 'id' and t.key not in RESERVED:
            if self.accept('('):
                args = []
                if self.t.key != ')':
                    args.append(self.expr())
                    while self.accept(','): args.append(self.expr())
                self.need(')')
                left = Node('function', t, tuple(args))
            else:
                member = self.ident().key if self.accept('.') else ''
                left = Node('ref', t, (member,))
        else:
            raise STError('SYNTAX', t, 'Expected an expression.', self.source)
        while self.t.key in PREC and PREC[self.t.key] >= minimum:
            op = self.take()
            right = self.expr(PREC[op.key] + 1)
            left = Node('binary', op, (left, right))
        return left

    def body(self, stop, case=False):
        nodes = []
        while self.t.key not in stop and self.t.kind != 'eof':
            if case and self.case_label(): break
            if self.accept(';'): continue
            nodes.append(self.statement())
        return nodes

    def case_label(self):
        # CASE labels are integer literals or constants, optionally ranges.
        j = self.i
        while j < len(self.tokens) and self.tokens[j].key not in {':',';',':=','(','<EOF>','END_CASE','ELSE'}:
            t = self.tokens[j]
            if t.kind not in {'id','number','typed'} and t.key not in {'-', '+', ',', '..'}: return False
            j += 1
        return self.tokens[j].key == ':'

    def statement(self):
        t = self.t
        if self.accept('IF'):
            branches = []
            condition = self.expr()
            self.need('THEN')
            branches.append((condition, self.body({'ELSIF','ELSE','END_IF'})))
            while self.accept('ELSIF'):
                condition = self.expr()
                self.need('THEN')
                branches.append((condition, self.body({'ELSIF','ELSE','END_IF'})))
            other = self.body({'END_IF'}) if self.accept('ELSE') else []
            self.need('END_IF')
            node = Node('if', t, (branches, other))
        elif self.accept('CASE'):
            selector = self.expr()
            self.need('OF')
            branches = []
            while self.t.key not in {'ELSE','END_CASE','<EOF>'}:
                labels = []
                while True:
                    lo = self.expr()
                    hi = self.expr() if self.accept('..') else lo
                    labels.append((lo, hi))
                    if not self.accept(','): break
                self.need(':')
                branches.append((labels, self.body({'ELSE','END_CASE'}, case=True)))
            other = self.body({'END_CASE'}) if self.accept('ELSE') else []
            self.need('END_CASE')
            node = Node('case', t, (selector, branches, other))
        elif self.accept('FOR'):
            var = Node('ref', self.ident(), ('',))
            self.need(':=')
            start = self.expr()
            self.need('TO')
            end = self.expr()
            step = self.expr() if self.accept('BY') else Node('literal', t, (1,), 'INT')
            self.need('DO')
            body = self.body({'END_FOR'})
            self.need('END_FOR')
            node = Node('for', t, (var,start,end,step,body))
        elif self.accept('WHILE'):
            cond = self.expr()
            self.need('DO')
            body = self.body({'END_WHILE'})
            self.need('END_WHILE')
            node = Node('while', t, (cond,body))
        elif self.accept('REPEAT'):
            body = self.body({'UNTIL'})
            self.need('UNTIL')
            cond = self.expr()
            self.need('END_REPEAT')
            node = Node('repeat', t, (cond,body))
        elif self.accept('RETURN') or self.accept('EXIT'):
            node = Node(t.key.lower(), t)
        else:
            name = self.ident()
            if self.accept('('):
                args = []
                if self.t.key != ')':
                    while True:
                        param = self.ident()
                        if self.accept('=>'):
                            direction = 'out'
                        else:
                            self.need(':=')
                            direction = 'in'
                        args.append((param, direction, self.expr()))
                        if not self.accept(','): break
                self.need(')')
                node = Node('fb', name, tuple(args))
            else:
                member = self.ident().key if self.accept('.') else ''
                self.need(':=')
                node = Node('assign', name, (Node('ref',name,(member,)),self.expr()))
        self.need(';')
        return node


def compatible(dest, src):
    return dest == src or (dest in NUM and src in NUM and
                           (dest == 'REAL' or src != 'REAL'))


class Semantic:
    def __init__(self, program):
        self.p = program

    def error(self, code, node, message):
        raise STError(code, node.token, message, self.p.source)

    def warn(self, code, node, message):
        self.p.warnings.append(STError(code,node.token,message,self.p.source).diagnostic)

    def symbol(self, n):
        s = self.p.symbols.get(n.token.key)
        if s is None: self.error('UNDECLARED', n, f'Variable {n.token.text} is undeclared.')
        return s

    def ref(self, n, called, write=False):
        s = self.symbol(n)
        member = n.args[0]
        if member:
            if s.typ not in FB or member not in FB[s.typ][1]:
                self.error('MEMBER', n, 'Invalid FB member.')
            if write: self.error('READONLY', n, 'Cannot write directly to an FB output.')
            if n.token.key not in called:
                self.error('FB_BEFORE_CALL', n, 'FB output read before a guaranteed call in the scan cycle.')
            n.typ = FB[s.typ][1][member]
        else:
            if s.typ in FB: self.error('TYPE', n, 'FB instance requires member access or a call.')
            if write and (s.constant or s.block == 'VAR_INPUT' or (s.address or '').startswith('%I')):
                self.error('READONLY', n, 'Cannot write to an input or constant.')
            n.typ = s.typ
        return n.typ

    def require(self, node, typ):
        if not compatible(typ, node.typ):
            self.error('TYPE', node, f'Expected type {typ}, got {node.typ}.')

    def expr(self, n, called, guarded=frozenset()):
        if n.kind == 'ref': return self.ref(n, called)
        if n.kind == 'literal': return n.typ
        types = [self.expr(a, called, guarded) for a in n.args]
        op = n.token.key
        if n.kind == 'unary':
            n.typ = types[0]
            if op == 'NOT':
                self.require(n.args[0], 'BOOL')
            elif n.typ not in NUM:
                self.error('TYPE',n,'Arithmetic sign operator requires a numeric type.')
        elif n.kind == 'binary':
            a,b = n.args
            x,y = types
            if op in {'AND','&','OR','XOR'}:
                self.require(a,'BOOL'); self.require(b,'BOOL')
                n.typ = 'BOOL'
            elif op in {'=','<>','<','>','<=','>='}:
                if not (x == y or x in NUM and y in NUM):
                    self.error('TYPE',n,'Incompatible comparison types.')
                n.typ = 'BOOL'
            else:
                if x == y == 'TIME' and op in {'+','-'}: n.typ = 'TIME'
                elif x in NUM and y in NUM and not (op == 'MOD' and 'REAL' in types):
                    n.typ = max(types, key=['WORD','INT','DINT','LINT','REAL'].index)
                else: self.error('TYPE',n,'Arithmetic operator is incompatible with the operand types.')
                if op in {'/','MOD'} and not (
                    b.kind == 'literal' and b.args[0] != 0 or
                    b.kind == 'ref' and b.token.key in guarded or
                    b.kind == 'function' and '_TO_' in b.token.key and b.args and
                    b.args[0].kind == 'ref' and b.args[0].token.key in guarded):
                    self.warn('DIV_ZERO',n,'Denominator may be zero; a guard condition is required.')
        elif n.kind == 'function':
            if op == 'LIMIT' and len(types)==3 and all(t in NUM for t in types):
                n.typ = max(types,key=['WORD','INT','DINT','LINT','REAL'].index)
            elif op == 'TRUNC' and types == ['REAL']:
                n.typ = 'DINT'
            elif '_TO_' in op and len(types)==1:
                src,dst = op.split('_TO_',1)
                if src not in TYPES or dst not in TYPES or types[0]!=src:
                    self.error('TYPE',n,'Type conversion signature mismatch.')
                n.typ = dst
            else: self.error('FUNCTION',n,'Unsupported function or signature.')
        return n.typ

    def guard(self, n):
        if n.kind == 'binary':
            a,b = n.args
            if n.token.key in {'AND','&'}: return self.guard(a) | self.guard(b)
            if a.kind == 'ref' and b.kind == 'literal' and b.args[0] == 0 and n.token.key in {'<>','>','<'}:
                return {a.token.key}
        return set()

    def body(self, body, called, depth=0, guarded=frozenset()):
        called = set(called)
        for n in body:
            if n.kind == 'assign':
                dest, value = n.args
                typ = self.ref(dest,called,True)
                self.expr(value,called,guarded)
                self.require(value,typ)
            elif n.kind == 'fb':
                s = self.symbol(n)
                if s.typ not in FB: self.error('FB_TYPE',n,'Call target is not an FB instance.')
                ins, outs = FB[s.typ]
                seen = set()
                for param,direction,value in n.args:
                    key = param.key
                    table = ins if direction == 'in' else outs
                    if key not in table or key in seen:
                        self.error('FB_PARAM',Node('param',param),'Invalid or duplicate FB parameter.')
                    seen.add(key)
                    if direction == 'in':
                        self.expr(value,called,guarded); self.require(value,table[key])
                    else:
                        if value.kind != 'ref': self.error('FB_PARAM',value,'Output requires a destination variable.')
                        typ = self.ref(value,called,True)
                        if not compatible(typ,table[key]): self.error('TYPE',value,'FB output type mismatch.')
                called.add(n.token.key)
            elif n.kind == 'if':
                branches,other = n.args
                paths = []
                for cond,block in branches:
                    self.expr(cond,called,guarded); self.require(cond,'BOOL')
                    paths.append(self.body(block,called,depth,guarded | self.guard(cond)))
                paths.append(self.body(other,called,depth,guarded))
                called = set.intersection(*paths)
            elif n.kind == 'case':
                selector,branches,other = n.args
                self.expr(selector,called,guarded)
                if selector.typ not in NUM - {'REAL'}: self.error('TYPE',selector,'CASE requires an integer.')
                paths = []
                for labels,block in branches:
                    for lo,hi in labels:
                        for label in (lo,hi):
                            self.expr(label,called,guarded)
                            if label.typ not in NUM - {'REAL'}: self.error('TYPE',label,'CASE label must be an integer.')
                    paths.append(self.body(block,called,depth,guarded))
                paths.append(self.body(other,called,depth,guarded))
                called = set.intersection(*paths)
            elif n.kind == 'for':
                var,start,end,step,block = n.args
                typ = self.ref(var,called,True)
                if typ not in NUM-{'REAL'}: self.error('TYPE',var,'FOR requires an integer variable.')
                for item in (start,end,step):
                    self.expr(item,called,guarded)
                    if item.typ not in NUM-{'REAL'}: self.error('TYPE',item,'FOR requires an integer.')
                if step.kind=='literal' and step.args[0]==0: self.error('LOOP',step,'BY must not be zero.')
                self.body(block,called,depth+1,guarded)
            elif n.kind in {'while','repeat'}:
                cond,block = n.args
                if n.kind=='while':
                    self.expr(cond,called,guarded); self.require(cond,'BOOL')
                    self.body(block,called,depth+1,guarded | self.guard(cond))
                else:
                    after = self.body(block,called,depth+1,guarded)
                    self.expr(cond,after,guarded); self.require(cond,'BOOL')
                    # EXIT can skip the remainder of a REPEAT body.
            elif n.kind == 'exit' and not depth:
                self.error('LOOP',n,'EXIT is only valid inside a loop.')
        return called

    def run(self):
        for s in self.p.symbols.values():
            if s.constant and s.initial is None:
                self.error('INITIAL',Node('ref',s.token),'Constant requires an initial value.')
            if s.initial:
                if s.typ in FB: self.error('TYPE',s.initial,'Direct FB initialization is not supported.')
                self.expr(s.initial,set()); self.require(s.initial,s.typ)
                if s.initial.kind == 'literal' and s.typ in {'INT','DINT','LINT','WORD'}:
                    bounds={'INT':(-32768,32767),'DINT':(-2**31,2**31-1),'LINT':(-2**63,2**63-1),'WORD':(0,65535)}
                    lo,hi=bounds[s.typ]
                    if not lo<=s.initial.args[0]<=hi: self.error('LITERAL',s.initial,'Initial value is outside the type range.')
        self.body(self.p.body,set())


def parse(source):
    try:
        return Parser(source).parse()
    except RecursionError:
        raise STError('DEPTH',Token('',1,1),'Nesting depth exceeded.',source) from None


def self_test():
    root = Path(__file__).parent / 'fixtures/st'
    passed = failed = 0
    for path in sorted(root.glob('*.st')):
        expected = path.with_suffix('.expect').read_text(encoding='utf-8').strip()
        try:
            p = parse(path.read_text(encoding='utf-8'))
            actual = 'OK' if not p.warnings else 'OK ' + ' '.join(w['code'] for w in p.warnings)
        except STError as e:
            actual = e.diagnostic['code']
        if actual == expected: passed += 1
        else:
            failed += 1
            print(f'{path.name}: {actual} != {expected}')
    print(f'parser: {passed} pass, {failed} fail')
    return failed == 0 and passed >= 40


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('file',nargs='?',type=Path)
    args=ap.parse_args()
    if args.self_test: raise SystemExit(0 if self_test() else 1)
    try:
        p=parse(args.file.read_text(encoding='utf-8'))
        print(f'OK: {len(p.symbols)} variables; warnings={p.warnings}')
    except STError as e:
        print(e)
        raise SystemExit(1)
