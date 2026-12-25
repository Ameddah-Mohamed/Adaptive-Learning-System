"""Arithmetic checker for worked solutions (standard library only).

Copied without changes to its logic from the V3.1 builder (`verify_math.py`, section 1), so that contributions are held to
the same rule as V3.1: every LaTeX segment is split at `=` or `\\approx`, purely numeric sides are evaluated, and
neighbouring sides must agree within the rounding shown. It reads only formulas written between $...$.
"""

import ast
import math
import operator
import re

# --------------------------------------------------------------------------- 1. generic arithmetic checker

FUNCS = {"lgten": math.log10, "lgtwo": math.log2, "ln": math.log, "exp": math.exp, "sqrt": math.sqrt, "tanh": math.tanh,
         "sig": lambda z: 1 / (1 + math.exp(-z)), "relu": lambda z: max(0.0, z)}
FUNC_NAMES = r"lgten|lgtwo|ln|exp|sqrt|tanh|sig|relu|LOG"   # no digits: see the implicit product rule


class _Eval(ast.NodeVisitor):
    def __init__(self, log_base=math.e):
        self.log = (lambda x: math.log(x)) if log_base == math.e else (lambda x: math.log10(x))

    def visit(self, node):
        if isinstance(node, ast.Expression):
            return self.visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            v = self.visit(node.operand)
            return -v if isinstance(node.op, ast.USub) else v
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)):
            a, b = self.visit(node.left), self.visit(node.right)
            if not (isinstance(a, float) and isinstance(b, float)):
                raise ValueError("arithmetic on a tuple")
            if isinstance(node.op, ast.Pow) and (abs(b) > 50 or abs(a) > 1e6):
                raise ValueError("power too large")
            result = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
                      ast.Pow: operator.pow}[type(node.op)](a, b)
            if isinstance(result, complex):
                raise ValueError("complex")
            return float(result)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1 and not node.keywords \
                and (node.func.id in FUNCS or node.func.id == "LOG"):
            arg = self.visit(node.args[0])
            if not isinstance(arg, float):
                raise ValueError("function of a tuple")
            return float(self.log(arg) if node.func.id == "LOG" else FUNCS[node.func.id](arg))
        if isinstance(node, ast.Tuple):
            return tuple(self.visit(e) for e in node.elts)
        raise ValueError(f"not numeric: {type(node).__name__}")


def _braced(s, i):
    """s[i] == '{': return (content, index after the closing brace)."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    raise ValueError("unbalanced")


def _replace_command(s, name, nargs, fmt):
    out, i = "", 0
    key = "\\" + name
    while True:
        k = s.find(key, i)
        if k < 0 or (k + len(key) < len(s) and s[k + len(key)].isalpha()):
            if k < 0:
                return out + s[i:]
            out += s[i:k + len(key)]
            i = k + len(key)
            continue
        out += s[i:k]
        j = k + len(key)
        args = []
        for _ in range(nargs):
            while j < len(s) and s[j] == " ":
                j += 1
            if j >= len(s) or s[j] != "{":
                raise ValueError("argument")
            a, j = _braced(s, j)
            args.append(_replace_command(a, name, nargs, fmt))
        out += fmt(*args)
        i = j


def to_python(expr):
    """LaTeX arithmetic -> Python expression text, or raise ValueError."""
    s = expr.strip().rstrip(".,;:")
    s = s.replace("{,}", "").replace("\\left", "").replace("\\right", "").replace("\\!", "").replace("\\,", " ")
    s = s.replace("\\;", " ").replace("\\ ", " ").replace("−", "-").replace("–", "-")
    s = _replace_command(s, "dfrac", 2, lambda a, b: f"(({a})/({b}))")
    s = _replace_command(s, "tfrac", 2, lambda a, b: f"(({a})/({b}))")
    s = _replace_command(s, "frac", 2, lambda a, b: f"(({a})/({b}))")
    s = re.sub(r"\\text\{\s*[A-Za-z ]*\}\s*$", "", s)          # a trailing unit: "\\text{ bytes}"
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)                     # 60,000
    s = re.sub(r"\\sqrt\s*(\d+(?:\.\d+)?)", r"\\sqrt{\1}", s)
    s = _replace_command(s, "sqrt", 1, lambda a: f"sqrt({a})")
    s = re.sub(r"\\log_\{?2\}?\s*\(", "lgtwo(", s)
    s = re.sub(r"\\log_\{?2\}?\s*([0-9.]+)", r"lgtwo(\1)", s)
    s = re.sub(r"\\log_\{?10\}?\s*\(", "lgten(", s)
    s = re.sub(r"\\log_\{?10\}?\s*([0-9.]+)", r"lgten(\1)", s)
    s = re.sub(r"\\ln\s*\(", "ln(", s)
    s = re.sub(r"\\ln\s*([0-9.]+)", r"ln(\1)", s)
    s = re.sub(r"\\sigma\s*\(", "sig(", s)
    s = re.sub(r"\\tanh\s*\(", "tanh(", s)
    s = re.sub(r"\\mathrm\{ReLU\}\s*\(", "relu(", s)
    s = re.sub(r"\be\^\{([^{}]*)\}", r"exp(\1)", s)
    s = re.sub(r"\be\^(-?[0-9.]+)", r"exp(\1)", s)
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s)
    s = re.sub(r"\^(-?[0-9.]+)", r"**\1", s)
    s = re.sub(r"\\times|\\cdot|×|·", "*", s)
    s = s.replace("[", "(").replace("]", ")").replace("{", "(").replace("}", ")")
    s = _bare_log(s)
    s = re.sub(r"(?<=[\d)])\s*\(", "*(", s)                         # implicit product: 8(9), (a)(b)
    if "\\" in s or re.search(r"[A-Za-z_]", re.sub(rf"\b({FUNC_NAMES})\(", "", s)):
        raise ValueError("symbols")
    if not re.search(r"\d", s):
        raise ValueError("no number")
    return s


def _bare_log(s):
    """'\\log x' with no base: LOG(x); its base (e or 10) is decided by the checker, which accepts either."""
    out, i = "", 0
    while True:
        k = s.find("\\log", i)
        if k < 0:
            return out + s[i:]
        j = k + 4
        if j < len(s) and (s[j].isalpha() or s[j] == "_"):
            out += s[i:j]
            i = j
            continue
        out += s[i:k]
        while j < len(s) and s[j] == " ":
            j += 1
        m = re.match(rf"(?:({FUNC_NAMES})\()|\(|(-?\d+(?:\.\d+)?)", s[j:])
        if not m:
            raise ValueError("log argument")
        if m.group(2):
            out += f"LOG({m.group(2)})"
            i = j + m.end()
            continue
        start, depth = j + m.end() - 1, 0
        for e in range(start, len(s)):
            depth += {"(": 1, ")": -1}.get(s[e], 0)
            if depth == 0:
                break
        else:
            raise ValueError("unbalanced")
        out += f"LOG({s[j:e + 1]})"
        i = e + 1


def evaluate(expr, log_base=math.e):
    return _Eval(log_base).visit(ast.parse(to_python(expr), mode="eval"))


def _shown_precision(expr):
    """The rounding unit of a literal right-hand side: 0.01 for '0.42', 1e-6 for '3.2 \\times 10^{-5}', None otherwise."""
    s = expr.strip().rstrip(".,;:")
    m = re.fullmatch(r"\(?-?\d+(?:\.(\d+))?\)?", s)
    if m:
        return 0.51 * 10.0 ** -len(m.group(1) or "")        # rounded to the shown decimals
    m = re.fullmatch(r"-?\d+(?:\.(\d+))?\s*\\times\s*10\^\{?(-?\d+)\}?", s)
    if m:
        return 1.01 * 10.0 ** (int(m.group(2)) - len(m.group(1) or ""))   # the slides truncate some mantissas
    return None


def _close(a, b, rhs_text):
    if isinstance(a, tuple) or isinstance(b, tuple):
        if not (isinstance(a, tuple) and isinstance(b, tuple)) or len(a) != len(b):
            return False
        parts = [p.strip() for p in rhs_text.strip().strip("()").split(",")]
        return all(_close(x, y, parts[i] if len(parts) == len(a) else "") for i, (x, y) in enumerate(zip(a, b)))
    unit = _shown_precision(rhs_text)
    tol = max(REL_TOL * max(abs(a), abs(b)), 1e-9)    # rounded intermediate values carried through a chain
    if unit is not None:
        tol = max(tol, unit)
    return abs(a - b) <= tol


REL_TOL = 0.01
MATH = re.compile(r"\$([^$]+)\$")


def numeric_pairs(text):
    """How many (lhs, rhs) pairs of the text were both evaluable: the checker's coverage."""
    count = 0
    for seg in MATH.findall(re.sub(r"```.*?```", " ", text, flags=re.S)):
        parts = re.split(r"=|\\approx|≈", seg)
        ok = []
        for p in parts:
            try:
                evaluate(p, 10 if "\\log" in seg else math.e)
                ok.append(True)
            except (ValueError, SyntaxError, ZeroDivisionError, OverflowError, TypeError, RecursionError):
                ok.append(False)
        count += sum(1 for a, b in zip(ok, ok[1:]) if a and b)
    return count


LITERAL = re.compile(r"(?<![\w.^{])\d+\.(\d+)(?![\d}])")


def _within_rounding(value, rhs, base):
    """Can the rounding of the decimals written in `rhs` (each off by up to half a unit) explain `value`?"""
    literals = list(LITERAL.finditer(rhs))
    if not literals or len(literals) > 6:
        return False
    low = high = None
    for signs in range(2 ** len(literals)):
        text, last = "", 0
        for k, m in enumerate(literals):
            unit = 0.5 * 10.0 ** -len(m.group(1))
            shifted = float(m.group(0)) + (unit if signs >> k & 1 else -unit)
            text += rhs[last:m.start()] + repr(shifted)
            last = m.end()
        text += rhs[last:]
        try:
            v = evaluate(text, base)
        except (ValueError, SyntaxError, ZeroDivisionError, OverflowError, TypeError, RecursionError):
            return False
        if not isinstance(v, float):
            return False
        low, high = (v, v) if low is None else (min(low, v), max(high, v))
    slack = REL_TOL * abs(value)
    return low - slack <= value <= high + slack


def _unit(part):
    m = re.search(r"\\text\{\s*([A-Za-z ]*)\}\s*$", part.strip().rstrip(".,;:"))
    return m.group(1).strip() if m else ""


def check_steps(text):
    """Return a list of findings {"segment", "lhs", "rhs", "lhs_value", "rhs_value"} for numeric chains that disagree."""
    findings = []
    prose = re.sub(r"```.*?```", " ", text, flags=re.S)
    for seg in MATH.findall(prose):
        parts = re.split(r"=|\\approx|≈", seg)
        if len(parts) < 2:
            continue
        bases = [math.e, 10] if "\\log" in seg and re.search(r"\\log(?![_a-zA-Z])", seg) else [math.e]
        failures = None
        for base in bases:
            values = []
            for p in parts:
                try:
                    values.append((p, evaluate(p, base)))
                except (ValueError, SyntaxError, ZeroDivisionError, OverflowError, TypeError, RecursionError):
                    values.append((p, None))
            current = [{"segment": seg[:200], "lhs": lp.strip()[:80], "rhs": rp.strip()[:80], "lhs_value": lv, "rhs_value": rv}
                       for (lp, lv), (rp, rv) in zip(values, values[1:])
                       if lv is not None and rv is not None and _unit(lp) == _unit(rp) and not _close(lv, rv, rp)
                       and not _within_rounding(lv, rp, base)]
            if failures is None or len(current) < len(failures):
                failures = current
        findings.extend(failures)
    return findings

# --------------------------------------------------------------------------- 2. step sizes

BINARY = re.compile(r"\\times|\\cdot|×|·|\*|\\[dt]?frac|/|\+|(?<=[\d)}\]])\s*-\s*(?=[\d(\\])")
FUNCTION = re.compile(r"\\log|\\ln|\\sigma|\\tanh|\\sqrt|\\exp|\be\^")
POWER_OF_TEN = re.compile(r"\\times\s*10\^\{?-?\d+\}?")


def _value(part, bases=(math.e, 10)):
    for base in bases:
        try:
            v = evaluate(part, base)
            if isinstance(v, float):
                return v
        except (ValueError, SyntaxError, ZeroDivisionError, OverflowError, TypeError, RecursionError):
            pass
    return None


def operations(part):
    """How many operations a written numeric expression asks the reader to do. `3.2 \\times 10^{-5}` is a number, not a step."""
    p = POWER_OF_TEN.sub("", part)
    return len(BINARY.findall(p)) + len(FUNCTION.findall(p))


def computed_steps(text):
    """[(operations, expression, result)] for every place where a numeric expression is followed by its value.

    In a chain `a = b = c` only the distance to the NEXT side counts: `2 \\times 3 + 4 = 6 + 4 = 10` is one step of two
    operations and one step of one operation.
    """
    out = []
    for seg in MATH.findall(re.sub(r"```.*?```", " ", text, flags=re.S)):
        parts = re.split(r"=|\\approx|≈", seg)
        for a, b in zip(parts, parts[1:]):
            before, after = operations(a), operations(b)
            if before > after and _value(a) is not None and _value(b) is not None:
                out.append((before - after, a.strip(), b.strip()))
    return out


def symbolic_jumps(text):
    """Places where a formula with symbols is followed at once by a bare number: the reader never sees the numbers put in."""
    out = []
    for seg in MATH.findall(re.sub(r"```.*?```", " ", text, flags=re.S)):
        parts = [p.strip() for p in re.split(r"=|\\approx|≈", seg)]
        for a, b in zip(parts, parts[1:]):
            if operations(a) >= 2 and _value(a) is None and re.fullmatch(r"-?\d+(?:\.\d+)?[.,;]?", b):
                out.append((a, b))
    return out
