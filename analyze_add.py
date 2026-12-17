"""Use a decorator + reflexivity functions (type, isinstance, vars, dir,
callable, __dict__, __bases__, __code__) to analyse ComplexIt.__add__."""
import functools
import complexit
from complexit import ComplexIt


def analyze(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        code = func.__code__
        print("=" * 55)
        print("Analysis of method:", func.__name__)
        print("=" * 55)
        print("callable(func)      :", callable(func))
        print("module / qualname   :", func.__module__, "/", func.__qualname__)
        print("co_argcount         :", code.co_argcount)
        print("parameters          :", code.co_varnames[:code.co_argcount])
        print("positional args     :", len(args), "| keyword args:", kwargs)
        for i, arg in enumerate(args):
            print("  arg %d -> value=%s | type=%s | isinstance(ComplexIt)=%s"
                  % (i, arg, type(arg).__name__, isinstance(arg, ComplexIt)))
            if hasattr(arg, "__dict__"):
                print("          vars =", vars(arg))
            else:
                print("          (no __dict__) real=%s imag=%s"
                      % (arg.real, arg.imag))
        result = func(*args, **kwargs)
        print("result              :", result)
        print("type(result)        :", type(result))
        print("vars(result)        :", vars(result))
        return result
    return wrapper


def analyze_module():
    print("=" * 55)
    print("Analysis of module complexit")
    print("=" * 55)
    print("public names in module :",
          [n for n in dir(complexit) if not n.startswith("__")])
    print("type(ComplexIt)        :", type(ComplexIt))
    print("ComplexIt.__bases__    :", ComplexIt.__bases__)
    print("ComplexIt.__doc__      :", ComplexIt.__doc__)
    print("methods in __dict__    :",
          [k for k, v in vars(ComplexIt).items() if callable(v)])
    obj = ComplexIt(1, 2)
    print("callable(ComplexIt)    :", callable(ComplexIt))
    print("callable(instance)     :", callable(obj))
    print("vars(instance)         :", vars(obj))


# Equivalent to writing @analyze above "def __add__" in the class
ComplexIt.__add__ = analyze(ComplexIt.__add__)


if __name__ == '__main__':
    analyze_module()
    a = ComplexIt(1, 3)
    b = ComplexIt(2, 4)
    print(a + b)
    print(a + 4.5)
