#!/usr/bin/env python3
import ast
import operator
import re
import sys
import urllib.parse
import urllib.request

URL = "http://challenges.ringzer0ctf.com:10032/"

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.floordiv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def token_value(token):
    low = token.lower()
    if low.startswith("0x"):
        return str(int(low, 16))
    if re.fullmatch(r"[01]{2,}", token):
        return str(int(token, 2))
    return token


def safe_eval(expr):
    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, int):
            return node.value
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](visit(node.operand))
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](visit(node.left), visit(node.right))
        raise ValueError(f"unsupported expression node: {ast.dump(node)}")

    normalized = re.sub(r"0x[0-9a-fA-F]+|[0-9]+", lambda m: token_value(m.group(0)), expr)
    return normalized, visit(ast.parse(normalized, mode="eval"))


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else None
    opener = urllib.request.build_opener()
    html = opener.open(URL, timeout=10).read().decode("utf-8", errors="replace")
    match = re.search(r"----- BEGIN MESSAGE -----<br />\s*(.*?)\s*=\s*\?<br />", html, re.S)
    if not match:
        print(html)
        raise SystemExit("could not locate equation")
    expr = re.sub(r"\s+", " ", match.group(1)).strip()
    normalized, answer = safe_eval(expr)
    submit_url = URL + "?" + urllib.parse.urlencode({"r": str(answer)})
    result = opener.open(submit_url, timeout=10).read().decode("utf-8", errors="replace")
    flag_match = re.search(r"FLAG-[A-Za-z0-9_-]+", result)
    if nonce:
        print(f"NONCE={nonce}")
    print(f"expr={expr}")
    print(f"normalized={normalized}")
    print(f"answer={answer}")
    if flag_match:
        print(f"FLAG={flag_match.group(0)}")
    print("----- RESPONSE -----")
    print(result)


if __name__ == "__main__":
    main()
