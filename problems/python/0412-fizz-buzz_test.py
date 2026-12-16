"""Hidden edge-case tests for 412. Run by Claude at `done`."""
import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "sol", pathlib.Path(__file__).with_name("0412-fizz-buzz.py"))
sol = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sol)

cases = {
    "n=1": (lambda: sol.fizz_buzz(1), ["1"]),
    "n=2": (lambda: sol.fizz_buzz(2), ["1", "2"]),
    "n=10000 length": (lambda: len(sol.fizz_buzz(10_000)), 10_000),
    "n=10000 last": (lambda: sol.fizz_buzz(10_000)[-1], "Buzz"),
    "n=30 item 30": (lambda: sol.fizz_buzz(30)[29], "FizzBuzz"),
    "n=30 item 27": (lambda: sol.fizz_buzz(30)[26], "Fizz"),
    "n=30 item 25": (lambda: sol.fizz_buzz(30)[24], "Buzz"),
    "returns strings": (lambda: all(isinstance(x, str) for x in sol.fizz_buzz(16)), True),
}
failed = 0
for name, (run, want) in cases.items():
    try:
        got = run()
    except Exception as e:
        got = f"{type(e).__name__}: {e}"
    if got != want:
        failed += 1
        print(f"FAIL {name}: expected {want!r}, got {got!r}")
print(f"{len(cases) - failed}/{len(cases)} hidden tests pass")
