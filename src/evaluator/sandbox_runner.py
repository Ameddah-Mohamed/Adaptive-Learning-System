"""
Code Sandbox Runner (Yacine's module: Grader, Sandbox & Safety).

Executes student Python / PyTorch submissions in an isolated subprocess with
timeout and resource protection, guarded by a static AST security check.

Design (defence-ready summary):
1. Static analysis first (cheap, zero risk): an ``ast.NodeVisitor`` scans the
   submitted source for forbidden imports, forbidden calls (eval/exec/open/...)
   and dangerous dunder attribute access. Violations carry the exact source
   line so the UI can highlight them.
2. If the code is clean it is executed inside a generated *harness script* in a
   fresh ``python`` subprocess:
      - restricted ``__builtins__`` whitelist (no eval/exec/open/input/...),
      - a guarded ``__import__`` that refuses dangerous modules at runtime
        (defence in depth on top of the AST check),
      - the official unittest suite for the task is run against the student
        namespace,
      - resource limits (CPU seconds, file size, open files) via ``resource``,
      - hard wall-clock timeout via ``subprocess.run(timeout=...)``.
3. The harness emits a single structured JSON payload after a sentinel marker
   (``__SANDBOX_RESULT_JSON__``) which the parent parses into a stable result
   dict. Runtime errors are mapped back to *student-relative* line numbers by
   compiling the submission with filename ``"submission.py"``, so the coding
   page can highlight the exact line that failed.

Contracts used by the app (see tests/test_sandbox.py, backend/app/api/sandbox.py):
- ``validate_code_safety(code) -> Optional[str]`` (None when the code is safe),
- ``CodeSandboxRunner.run_submission(task_id, code) -> dict`` with keys
  ``task/success/passed/total/output/has_error/error_type/error_line/details``.
"""

import ast
import logging
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

from src.evaluator.coding_tasks.task_01_bpe import TEST_SUITE as BPE_TEST_SUITE  # noqa: E402
from src.evaluator.coding_tasks.task_02_attention import TEST_SUITE as ATTN_TEST_SUITE  # noqa: E402
from src.evaluator.coding_tasks.task_03_perplexity import TEST_SUITE as PERP_TEST_SUITE  # noqa: E402

# --------------------------------------------------------------------------- #
# Task registry
# --------------------------------------------------------------------------- #

TASKS = {
    "task_01_bpe": {
        "title": "Assignment 1: Byte-Pair Encoding (BPE) Tokenizer",
        "chapter": 2,
        "test_suite": BPE_TEST_SUITE,
        "expected_tests": 2,
        "timeout": 6.0,
    },
    "task_02_attention": {
        "title": "Assignment 2: Scaled Dot-Product Attention in PyTorch",
        "chapter": 9,
        "test_suite": ATTN_TEST_SUITE,
        "expected_tests": 3,
        "timeout": 6.0,
    },
    "task_03_perplexity": {
        "title": "Assignment 3: Language Model Perplexity",
        "chapter": 3,
        "test_suite": PERP_TEST_SUITE,
        "expected_tests": 2,
        "timeout": 6.0,
    },
}

# --------------------------------------------------------------------------- #
# Static AST security policy
# --------------------------------------------------------------------------- #

# Modules that give access to the filesystem, other processes, the network or
# the interpreter itself. Only the top-level package name is checked, so
# ``os.path`` and ``from subprocess import run`` are both caught.
DANGEROUS_MODULES = {
    "os", "sys", "subprocess", "socket", "shutil", "pty", "pathlib",
    "commands", "urllib", "http", "requests", "ftplib", "telnetlib",
    "multiprocessing", "threading", "ctypes", "cffi", "builtins",
    "importlib", "signal", "inspect", "runpy", "compileall", "platform",
    "pickle", "shelve", "dill", "marshal", "code", "codeop", "webbrowser",
    "posix", "nt", "resource", "pdb", "site", "tempfile", "glob", "filecmp",
}

# Direct calls that execute arbitrary code, touch files or escape the sandbox.
DANGEROUS_CALLS = {
    "eval", "exec", "compile", "__import__", "open", "input",
    "globals", "locals", "vars", "breakpoint", "exit", "quit",
    "getattr", "delattr", "setattr",
}

# Dangerous method calls on objects (e.g. ``os.system(...)``, ``shutil.rmtree``).
DANGEROUS_METHOD_CALLS = {
    "system", "popen", "kill", "startfile",        # shell / process
    "remove", "unlink", "rename", "mkdir", "rmdir",  # filesystem
    "makedirs", "removedirs", "rmtree", "move", "chdir",
    "setuid", "setgid", "fork", "execv", "execvp", "spawn",
}

# Dunder attributes used in classic sandbox escapes.
DANGEROUS_ATTRIBUTES = {
    "__subclasses__", "__globals__", "__code__", "__builtins__",
    "__bases__", "__mro__", "__init_subclass__", "__reduce__",
    "__reduce_ex__", "__loader__", "__spec__", "__dict__",
}

# Runtime import blacklist (harness-side defence in depth).
RUNTIME_BLOCKED_MODULES = sorted(DANGEROUS_MODULES)


class SecurityVisitor(ast.NodeVisitor):
    """Collects every security violation with its source line number."""

    def __init__(self):
        self.violations: List[Dict[str, Any]] = []

    def _flag(self, node: ast.AST, kind: str, message: str, target: str = ""):
        self.violations.append({
            "kind": kind,
            "message": message,
            "line": getattr(node, "lineno", None),
            "target": target,
        })

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            base = alias.name.split(".")[0]
            if base in DANGEROUS_MODULES:
                self._flag(
                    node, "forbidden_import",
                    f"Security restriction: Importing '{base}' is not permitted in the sandbox.",
                    target=base,
                )
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom):
        if node.module:
            base = node.module.split(".")[0]
            if base in DANGEROUS_MODULES:
                self._flag(
                    node, "forbidden_import",
                    f"Security restriction: Importing from '{base}' is not permitted in the sandbox.",
                    target=base,
                )
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call):
        func = node.func
        if isinstance(func, ast.Name) and func.id in DANGEROUS_CALLS:
            self._flag(
                node, "forbidden_call",
                f"Security restriction: Calling '{func.id}()' is not permitted in the sandbox.",
                target=func.id,
            )
        elif isinstance(func, ast.Attribute) and (
                func.attr in DANGEROUS_CALLS or func.attr in DANGEROUS_METHOD_CALLS):
            self._flag(
                node, "forbidden_call",
                f"Security restriction: Calling '.{func.attr}()' is not permitted in the sandbox.",
                target=func.attr,
            )
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute):
        if node.attr in DANGEROUS_ATTRIBUTES:
            self._flag(
                node, "forbidden_attribute",
                f"Security restriction: Accessing attribute '{node.attr}' is not permitted in the sandbox.",
                target=node.attr,
            )
        self.generic_visit(node)


def validate_code_safety(code: str) -> Optional[str]:
    """
    Statically analyze student code with the AST security visitor.

    Returns:
        ``None`` when the code is safe, otherwise a human-readable error
        message for the *first* violation found (with its line number).
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return f"SyntaxError: {e.msg} (line {e.lineno})"

    visitor = SecurityVisitor()
    visitor.visit(tree)
    if visitor.violations:
        first = visitor.violations[0]
        if first.get("line"):
            return f"{first['message']} (line {first['line']})"
        return first["message"]
    return None


def find_security_violations(code: str) -> List[Dict[str, Any]]:
    """Full violation list (used by the intrusion detector, not just the first)."""
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return [{"kind": "syntax_error", "message": f"SyntaxError: {e.msg}", "line": e.lineno}]
    visitor = SecurityVisitor()
    visitor.visit(tree)
    return visitor.violations


# --------------------------------------------------------------------------- #
# Execution harness (runs inside the isolated subprocess)
# --------------------------------------------------------------------------- #

# NOTE: braces in this template must stay literal (no str.format); the student
# code and expected-test count are injected with .replace() on the tokens below.
HARNESS_TEMPLATE = '''# --- ISOLATED SANDBOX HARNESS (auto-generated) ---
import builtins as _builtins
import json as _json
import sys as _sys
import traceback as _traceback
import unittest as _unittest

_SANDBOX_MARKER = "__SANDBOX_RESULT_JSON__"
_EXPECTED_TOTAL = /*@EXPECTED_TOTAL@*/

_RUNTIME_BLOCKED = set(/*@BLOCKED_MODULES@*/)

# Restricted builtins: everything the task suites legitimately need, nothing
# that can execute code, touch files or reach the interpreter internals.
def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    base = name.split(".")[0]
    if base in _RUNTIME_BLOCKED:
        raise ImportError("Import of '%s' is blocked inside the sandbox." % base)
    return _builtins.__import__(name, globals, locals, fromlist, level)

_SAFE_BUILTINS = {
    "__import__": _safe_import, "__build_class__": _builtins.__build_class__,
    "abs": abs, "all": all, "any": any, "ascii": ascii, "bin": bin, "bool": bool,
    "bytes": bytes, "callable": callable, "chr": chr, "complex": complex,
    "dict": dict, "divmod": divmod, "enumerate": enumerate, "filter": filter,
    "float": float, "format": format, "frozenset": frozenset, "hash": hash,
    "hex": hex, "int": int, "isinstance": isinstance, "issubclass": issubclass,
    "iter": iter, "len": len, "list": list, "map": map, "max": max, "min": min,
    "next": next, "object": object, "oct": oct, "ord": ord, "pow": pow,
    "print": print, "range": range, "repr": repr, "reversed": reversed,
    "round": round, "set": set, "slice": slice, "sorted": sorted, "str": str,
    "sum": sum, "tuple": tuple, "type": type, "zip": zip,
    "True": True, "False": False, "None": None,
    # Common exception types so student code can raise/catch normally.
    "ArithmeticError": ArithmeticError, "AssertionError": AssertionError,
    "AttributeError": AttributeError, "Exception": Exception,
    "IndexError": IndexError, "KeyError": KeyError, "NotImplementedError": NotImplementedError,
    "RuntimeError": RuntimeError, "StopIteration": StopIteration,
    "TypeError": TypeError, "ValueError": ValueError, "ZeroDivisionError": ZeroDivisionError,
    "OverflowError": OverflowError, "RecursionError": RecursionError,
}

def _student_error_line(tb):
    """Deepest traceback frame belonging to the student's 'submission.py'."""
    deepest = None
    while tb is not None:
        code = tb.tb_frame.f_code
        if code.co_filename == "submission.py":
            deepest = tb.tb_lineno
        tb = tb.tb_next
    return deepest

class _StructuredResult(_unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.records = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.records.append({"name": getattr(test, "_testMethodName", str(test)),
                             "status": "PASSED", "message": "", "line": None})

    def addFailure(self, test, err):
        super().addFailure(test, err)
        exctype, value, tb = err
        self.records.append({"name": getattr(test, "_testMethodName", str(test)),
                             "status": "FAILED", "line": _student_error_line(tb),
                             "message": "%s: %s" % (exctype.__name__, value)})

    def addError(self, test, err):
        super().addError(test, err)
        exctype, value, tb = err
        self.records.append({"name": getattr(test, "_testMethodName", str(test)),
                             "status": "ERROR", "line": _student_error_line(tb),
                             "message": "%s: %s" % (exctype.__name__, value)})

# --- STUDENT SUBMISSION (executed in a restricted namespace) ---
_student_ns = {"__name__": "submission", "__builtins__": _SAFE_BUILTINS}
try:
    exec(compile(/*@STUDENT_CODE@*/, "submission.py", "exec"), _student_ns)
    import types as _types
    for _k, _v in list(_student_ns.items()):
        if _k.startswith("__"):
            continue
        if isinstance(_v, (_types.FunctionType, type)):
            globals()[_k] = _v
except SyntaxError as _e:
    print(_SANDBOX_MARKER + _json.dumps({
        "success": False, "fatal": True, "passed": 0, "total": _EXPECTED_TOTAL,
        "error_type": "SyntaxError",
        "details": [{"name": "submission_compile", "status": "ERROR", "line": _e.lineno,
                     "message": "SyntaxError: %s" % _e.msg}]}))
    _sys.exit(0)
except BaseException as _e:
    _line = _student_error_line(_sys.exc_info()[2])
    print(_SANDBOX_MARKER + _json.dumps({
        "success": False, "fatal": True, "passed": 0, "total": _EXPECTED_TOTAL,
        "error_type": type(_e).__name__,
        "details": [{"name": "submission_import", "status": "ERROR", "line": _line,
                     "message": "%s: %s" % (type(_e).__name__, _e)}]}))
    _sys.exit(0)

# --- OFFICIAL UNIT TEST SUITE ---
/*@TEST_SUITE@*/

# --- STRUCTURED RUNNER ---
if __name__ == "__main__":
    suite = _unittest.defaultTestLoader.loadTestsFromModule(_sys.modules[__name__])
    result = _StructuredResult()
    suite.run(result)
    passed = len([r for r in result.records if r["status"] == "PASSED"])
    payload = {
        "success": result.wasSuccessful() and passed == len(result.records) and len(result.records) == _EXPECTED_TOTAL,
        "fatal": False,
        "passed": passed,
        "total": len(result.records) if result.records else _EXPECTED_TOTAL,
        "details": result.records,
    }
    print(_SANDBOX_MARKER + _json.dumps(payload))
'''

# Marker injected into the template before executing the test suite.
STUDENT_CODE_TOKEN = "/*@STUDENT_CODE@*/"
TEST_SUITE_TOKEN = "/*@TEST_SUITE@*/"
EXPECTED_TOTAL_TOKEN = "/*@EXPECTED_TOTAL@*/"
BLOCKED_MODULES_TOKEN = "/*@BLOCKED_MODULES@*/"

_MAIN_BLOCK_RE = re.compile(r"if\s+__name__\s*==\s*[\"']__main__[\"']\s*:.*$", re.DOTALL)


def build_harness(student_code: str, test_suite: str, expected_total: int) -> str:
    """Generate the isolated harness script for one submission."""
    cleaned_suite = _MAIN_BLOCK_RE.sub("", test_suite)
    return (
        HARNESS_TEMPLATE
        .replace(STUDENT_CODE_TOKEN, repr(student_code))
        .replace(BLOCKED_MODULES_TOKEN, repr(RUNTIME_BLOCKED_MODULES))
        .replace(EXPECTED_TOTAL_TOKEN, str(expected_total))
        .replace(TEST_SUITE_TOKEN, cleaned_suite)
    )


def _format_report(task_title: str, details: List[Dict[str, Any]],
                   passed: int, total: int, user_prints: str = "",
                   fatal: bool = False) -> str:
    lines = [
        "======================= CODE EXECUTION REPORT =======================",
        f"Assignment: {task_title}",
        f"Total Tests: {total} | Passed: {passed} | Failed: {total - passed}",
        "",
    ]
    for item in details:
        badge = f"[{item.get('status', 'UNKNOWN')}]"
        line_no = item.get("line")
        line_info = f" (student code line {line_no})" if line_no else ""
        msg = f": {item.get('message', '')}" if item.get("message") else ""
        lines.append(f"{badge} {item.get('name', 'test')}{line_info}{msg}")
    lines.append("======================================================================")
    if user_prints:
        lines.append("")
        lines.append("[Standard Output]:")
        lines.append(user_prints)
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Sandbox runner
# --------------------------------------------------------------------------- #

class CodeSandboxRunner:
    """Runs one student submission against one coding task, safely."""

    def __init__(self, timeout_seconds: float = 6.0):
        self.timeout_seconds = float(timeout_seconds)
        logger.info("CodeSandboxRunner initialized (timeout=%.1fs, AST guard active).",
                    self.timeout_seconds)

    # ---------------------------- public API ---------------------------- #

    def run_submission(self, task_name: str, code: str) -> Dict[str, Any]:
        task_info = TASKS.get(task_name)
        if not task_info:
            return self._error_result(
                task_name, expected_total=0, error_type="TaskNotFound",
                output=f"Task '{task_name}' not found.",
            )

        expected_total = int(task_info.get("expected_tests", 2))
        timeout = float(task_info.get("timeout", self.timeout_seconds))

        # 1. Static AST security check (blocks before anything runs).
        violations = find_security_violations(code)
        if violations:
            first = violations[0]
            msg = first["message"]
            if first.get("line"):
                msg += f" (line {first['line']})"
            error_type = "SyntaxError" if first["kind"] == "syntax_error" else "SecurityViolation"
            return {
                "task": task_name,
                "success": False,
                "has_error": True,
                "error_type": error_type,
                "error_line": first.get("line"),
                "passed": 0,
                "total": expected_total,
                "elapsed_seconds": 0.0,
                "returncode": None,
                "output": f"{msg}\nCode execution aborted. "
                          f"Forbidden operations: {len(violations)}.",
                "security_violations": violations,
                "details": [{"name": "security_check", "status": "BLOCKED",
                             "message": first["message"], "line": first.get("line")}],
            }

        # 2. Isolated subprocess execution.
        harness = build_harness(code, task_info["test_suite"], expected_total)
        with tempfile.TemporaryDirectory(prefix="nlp_sandbox_") as tmp_dir:
            harness_path = os.path.join(tmp_dir, "harness.py")
            with open(harness_path, "w", encoding="utf-8") as fh:
                fh.write(harness)

            env = {
                "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
                "HOME": tmp_dir,
                "TMPDIR": tmp_dir,
                "PYTHONIOENCODING": "utf-8",
                "PYTHONDONTWRITEBYTECODE": "1",
                "OMP_NUM_THREADS": "2",
                "MKL_NUM_THREADS": "2",
                "LANG": "C.UTF-8",
                "LC_ALL": "C.UTF-8",
            }
            # No PYTHONPATH on purpose: the sandbox must not reach project code.
            if os.name == "nt":
                # Windows needs a minimal set of system variables for the C
                # runtime and Winsock to initialise inside the child process.
                # Without SystemRoot, socket creation fails with WinError
                # 10106 ("service provider could not be initialised"), which
                # surfaces when heavy libraries such as torch are imported.
                for key in ("SystemRoot", "windir", "SystemDrive",
                            "COMPUTERNAME", "USERPROFILE", "APPDATA",
                            "LOCALAPPDATA", "ProgramFiles", "ProgramData",
                            "CommonProgramFiles", "PROCESSOR_ARCHITEW6432",
                            "PROCESSOR_ARCHITECTURE", "NUMBER_OF_PROCESSORS"):
                    value = os.environ.get(key)
                    if value:
                        env[key] = value
                # Keep scratch files inside the sandbox temp dir on Windows.
                env["TEMP"] = tmp_dir
                env["TMP"] = tmp_dir           
            start = time.time()
            try:
                # preexec_fn (rlimits) is POSIX-only; on Windows we degrade
                # gracefully to the wall-clock timeout enforced by
                # subprocess.run itself.
                popen_kwargs: Dict[str, Any] = {}
                if os.name != "nt":
                    popen_kwargs["preexec_fn"] = self._make_limits(timeout)
                proc = subprocess.run(
                    [sys.executable, "-I", harness_path],
                    capture_output=True, text=True, cwd=tmp_dir, env=env,
                    timeout=timeout, **popen_kwargs,
                )
                elapsed = round(time.time() - start, 3)
                return self._parse_proc_output(
                    task_name, task_info, expected_total, proc, elapsed
                )
            except subprocess.TimeoutExpired:
                elapsed = round(time.time() - start, 3)
                return {
                    "task": task_name,
                    "success": False,
                    "has_error": True,
                    "error_type": "Timeout",
                    "error_line": None,
                    "passed": 0,
                    "total": expected_total,
                    "elapsed_seconds": elapsed,
                    "returncode": None,
                    "output": f"Execution timed out after {timeout}s. "
                              "Watch out for infinite loops or blocking calls!",
                    "details": [{"name": "execution", "status": "TIMEOUT",
                                 "message": f"Exceeded {timeout}s wall-clock limit",
                                 "line": None}],
                }
            except Exception as exc:  # sandbox infrastructure failure
                logger.exception("Sandbox infrastructure error")
                return self._error_result(
                    task_name, expected_total, error_type="SandboxError",
                    output=f"System sandbox error: {exc}",
                )

    # --------------------------- internals ------------------------------ #

    @staticmethod
    def _make_limits(timeout: float):
        """Resource limits applied to the child process (POSIX only).

        On Windows this is never invoked: subprocess.run's ``timeout``
        (wall clock) is the enforced limit there.
        """
        cpu_limit = int(math.ceil(timeout)) + 2  # hard backstop behind the wall clock

        def _limits():  # pragma: no cover - runs in the forked child
            try:
                import resource
                resource.setrlimit(resource.RLIMIT_CPU, (cpu_limit, cpu_limit))
                resource.setrlimit(resource.RLIMIT_FSIZE, (1_000_000, 1_000_000))
                resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))
            except Exception:
                pass

        return _limits

    def _parse_proc_output(self, task_name, task_info, expected_total, proc, elapsed):
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""

        match = re.search(r"__SANDBOX_RESULT_JSON__(.*)$", stdout, re.MULTILINE)
        if match:
            try:
                data = __import__("json").loads(match.group(1).strip())
                details = data.get("details", [])
                passed = int(data.get("passed", 0))
                total = int(data.get("total", expected_total)) or expected_total
                fatal = bool(data.get("fatal", False))
                user_prints = stdout[: match.start()].strip()

                success = (not fatal and proc.returncode == 0
                           and passed == total and total == expected_total)

                if fatal:
                    output = _format_report(
                        task_info["title"], details, passed, total,
                        user_prints, fatal=True,
                    )
                    error_line = details[0].get("line") if details else None
                else:
                    output = _format_report(
                        task_info["title"], details, passed, total, user_prints
                    )
                    error_line = next(
                        (d.get("line") for d in details
                         if d.get("status") in ("FAILED", "ERROR") and d.get("line")),
                        None,
                    )

                return {
                    "task": task_name,
                    "success": success,
                    "has_error": not success,
                    "error_type": None if success else (
                        details[0].get("message", "").split(":")[0] if fatal
                        else "TestFailure"
                    ),
                    "error_line": error_line,
                    "passed": passed,
                    "total": total,
                    "elapsed_seconds": elapsed,
                    "returncode": proc.returncode,
                    "output": output,
                    "details": details,
                }
            except Exception:
                logger.warning("Failed to parse sandbox JSON payload; falling back.")

        # No structured payload: the harness itself crashed (e.g. killed by
        # rlimit) or produced unexpected output.
        combined = (stderr.strip() or stdout.strip()) or "No output captured."
        return {
            "task": task_name,
            "success": False,
            "has_error": True,
            "error_type": "RuntimeError",
            "error_line": self._extract_crash_line(combined),
            "passed": 0,
            "total": expected_total,
            "elapsed_seconds": elapsed,
            "returncode": proc.returncode,
            "output": f"Runtime / Compilation Error:\n{combined}",
            "details": [{"name": "harness", "status": "ERROR",
                         "message": combined[:400], "line": None}],
        }

    @staticmethod
    def _extract_crash_line(text: str) -> Optional[int]:
        """Best-effort line number from a raw traceback in captured output."""
        m = re.search(r'[Ff]ile "submission\.py", line (\d+)', text)
        if m:
            return int(m.group(1))
        return None

    @staticmethod
    def _error_result(task_name: str, expected_total: int, error_type: str,
                      output: str) -> Dict[str, Any]:
        return {
            "task": task_name,
            "success": False,
            "has_error": True,
            "error_type": error_type,
            "error_line": None,
            "passed": 0,
            "total": expected_total,
            "elapsed_seconds": 0.0,
            "returncode": None,
            "output": output,
            "details": [{"name": "sandbox", "status": "ERROR", "message": output,
                         "line": None}],
        }


if __name__ == "__main__":
    runner = CodeSandboxRunner()
    demo = (
        "import math\n\n"
        "def compute_perplexity(log_probabilities: list[float], N: int) -> float:\n"
        "    cross_entropy = - (1.0 / N) * sum(log_probabilities)\n"
        "    return math.exp(cross_entropy)\n"
    )
    print(runner.run_submission("task_03_perplexity", demo)["output"])
