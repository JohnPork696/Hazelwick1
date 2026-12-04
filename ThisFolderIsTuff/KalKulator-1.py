# KalKulator-1

import ast as v1
import math as v2
import operator as v3
import re as v4

v5 = ("x", "y", "z", "A", "B", "C", "D", "E")
v6 = {"pi": v2.pi, "eu": v2.e}
v7 = {v21: 0 for v21 in v5}

v8 = v4.compile(r"([A-Za-z_]\w*)\s*=\s*(.+)")
v9 = v4.compile(r"pwr(t?)(\d+)")

v10 = """
KalKulator-1 commands
  Arithmetic:   +  -  *  /  ( )      e.g. (3 + 4) * 2
  Times with x: x between two things means times
                  2x3 -> 6     2xpi -> 2 * pi     2x2x -> 2 * 2x
  Variables:    x y z A B C D E      e.g. E = 5   then   2E
                  x on its own or at the end is the variable: 2x -> 2 * x
  Constants:    pi, eu
  sqr(n)        square           sqrt(n)    square root
  cb(n)         cube             cbrt(n)    cube root
  pwrK(n)       n to the power K        e.g. pwr4(2)    -> 16
  pwrtK(n)      K-th root of n          e.g. pwrt4(256) -> 4
  vars          show all variables
  help          show this help
  quit / exit   leave the calculator
"""


def v11(v12, v13):
    """Power using floats so huge exponents raise OverflowError instead of hanging."""
    v14 = float(v12) ** float(v13)
    if isinstance(v14, complex):
        raise ValueError("Result is not a real number.")
    return v14


def v15(v16, v17):
    if v17 == 0:
        raise ValueError("Cannot take a 0th root.")
    if v16 < 0:
        if v17 % 2 == 1:
            return -v11(-v16, 1 / v17)
        raise ValueError("Cannot take an even root of a negative number.")
    return v11(v16, 1 / v17)


v18 = {
    "sqr": lambda v19: v11(v19, 2),
    "sqrt": lambda v19: v15(v19, 2),
    "cb": lambda v19: v11(v19, 3),
    "cbrt": lambda v19: v15(v19, 3),
}


def v20(v21):
    if v21 in v18:
        return v18[v21]
    v22 = v9.fullmatch(v21)
    if v22:
        v23, v17 = v22.group(1), int(v22.group(2))
        if v23:
            return lambda v19: v15(v19, v17)
        return lambda v19: v11(v19, v17)
    raise NameError(f"Unknown function '{v21}'. Type 'help' for the list.")


v24 = {
    v1.Add: v3.add,
    v1.Sub: v3.sub,
    v1.Mult: v3.mul,
    v1.Div: v3.truediv,
    v1.Mod: v3.mod,
    v1.Pow: v11,
}
v25 = {v1.UAdd: v3.pos, v1.USub: v3.neg}


def v26(v27):
    """Safely evaluate a parsed expression (no eval())."""
    if isinstance(v27, v1.Expression):
        return v26(v27.body)

    if isinstance(v27, v1.Constant):
        if isinstance(v27.value, (int, float)) and not isinstance(v27.value, bool):
            return v27.value
        raise SyntaxError("Only numbers are allowed.")

    if isinstance(v27, v1.Name):
        if v27.id in v7:
            return v7[v27.id]
        if v27.id in v6:
            return v6[v27.id]
        raise NameError(f"Unknown name '{v27.id}'.")

    if isinstance(v27, v1.BinOp) and type(v27.op) in v24:
        return v24[type(v27.op)](v26(v27.left), v26(v27.right))

    if isinstance(v27, v1.UnaryOp) and type(v27.op) in v25:
        return v25[type(v27.op)](v26(v27.operand))

    if isinstance(v27, v1.Call) and isinstance(v27.func, v1.Name):
        if len(v27.args) != 1 or v27.keywords:
            raise SyntaxError(f"'{v27.func.id}' takes exactly one number.")
        return v20(v27.func.id)(v26(v27.args[0]))

    raise SyntaxError("Unsupported expression.")


v38 = v4.compile(r"(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?")
v39 = v4.compile(r"pwrt?\d+|sqrt|sqr|cbrt|cb|pi|eu|[xyzABCDE]")


def v40(v29):
    """Split the input into tokens: (kind, text). Kinds: num, var, const, func, op."""
    v41 = []
    v42 = 0
    while v42 < len(v29):
        v43 = v29[v42]
        if v43.isspace():
            v42 += 1
            continue
        if v43.isdigit() or v43 == ".":
            v22 = v38.match(v29, v42)
            if not v22:
                raise SyntaxError("Invalid number.")
            v41.append(("num", v22.group()))
            v42 = v22.end()
            continue
        if v43.isalpha() or v43 == "_":
            v22 = v39.match(v29, v42)
            if not v22:
                v44 = v4.match(r"[A-Za-z_]+", v29[v42:]).group()
                raise NameError(f"Unknown name '{v44}'. Type 'help' for the list.")
            v45 = v22.group()
            if v45 in v7:
                v41.append(("var", v45))
            elif v45 in v6:
                v41.append(("const", v45))
            else:
                v41.append(("func", v45))
            v42 = v22.end()
            continue
        if v29.startswith("**", v42):
            v41.append(("op", "**"))
            v42 += 2
            continue
        if v43 == "^":
            v41.append(("op", "**"))  # allow 2^3 as a shortcut
            v42 += 1
            continue
        if v43 in "+-*/%()":
            v41.append(("op", v43))
            v42 += 1
            continue
        raise SyntaxError(f"Unexpected character '{v43}'.")
    return v41


def v46(v47):
    """True if this token can end a value (number, variable, constant, ')')."""
    return v47 is not None and (v47[0] in ("num", "var", "const") or v47 == ("op", ")"))


def v48(v47):
    """True if this token can start a value (number, variable, constant, function, '(')."""
    return v47 is not None and (v47[0] in ("num", "var", "const", "func") or v47 == ("op", "("))


def v49(v29):
    """Turn KalKulator input into a plain Python expression.

    x between two values means times (2x3, 2xpi, 2x2x -> 2 * 2 * x);
    otherwise x is the variable, and a value written right after another
    one is multiplied (2x -> 2 * x, 2pi -> 2 * pi, 3(4) -> 3 * (4)).
    """
    v41 = v40(v29)
    v50 = []
    for v42, v47 in enumerate(v41):
        v51 = v41[v42 - 1] if v42 > 0 else None
        v52 = v41[v42 + 1] if v42 + 1 < len(v41) else None
        if v47 == ("var", "x") and v46(v51) and v48(v52):
            v47 = ("op", "*")
        elif v50 and v46(v50[-1]) and v48(v47):
            v50.append(("op", "*"))
        v50.append(v47)
    return " ".join(v53 for _, v53 in v50)


def v28(v29):
    return v26(v1.parse(v49(v29), mode="eval"))


def v30(v16):
    if isinstance(v16, float):
        if v2.isinf(v16) or v2.isnan(v16):
            return str(v16)
        v31 = round(v16)
        if abs(v16 - v31) < 1e-9 * max(1, abs(v16)) and abs(v31) < 1e15:
            return str(int(v31))
        return f"{v16:.10g}"
    return str(v16)


def v32():
    for v21 in v5:
        print(f"  {v21} = {v30(v7[v21])}")


def v33(v35):
    v22 = v8.fullmatch(v35)
    if v22:
        v21, v29 = v22.groups()
        if v21 not in v7:
            raise NameError(f"'{v21}' is not a variable. Use one of: {', '.join(v5)}")
        v16 = v28(v29)
        v7[v21] = v16
        return f"{v21} = {v30(v16)}"
    return v30(v28(v35))


def v34():
    print("KalKulator ready!")
    while True:
        try:
            v35 = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not v35:
            continue
        v36 = v35.lower()
        if v36 in ("quit", "exit"):
            print("Goodbye!")
            break
        if v36 == "help":
            print(v10)
            continue
        if v36 == "vars":
            v32()
            continue

        print("...", flush=True)
        try:
            print(v33(v35))
        except ZeroDivisionError:
            print("Error: Division by zero.")
        except OverflowError:
            print("Error: Number too large.")
        except SyntaxError as v37:
            print(f"Error: {v37.msg if getattr(v37, 'msg', None) else 'Invalid expression.'}")
        except (ValueError, NameError) as v37:
            print(f"Error: {v37}")
        except Exception as v37:
            print(f"Error: {v37}")


if __name__ == "__main__":
    v34()