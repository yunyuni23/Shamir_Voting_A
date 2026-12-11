
def mod_add(a, b, p):
    """有限域加法"""
    return (a + b) % p


def mod_sub(a, b, p):
    """有限域减法"""
    return (a - b) % p


def mod_mul(a, b, p):
    """有限域乘法"""
    return (a * b) % p


def mod_inv(a, p):
    """有限域乘法逆元"""
    if a % p == 0:
        raise ZeroDivisionError("0 没有乘法逆元")

    return pow(a, -1, p)


def mod_div(a, b, p):
    """有限域除法"""
    return mod_mul(a, mod_inv(b, p), p)


if __name__ == "__main__":
    p = 101

    print("有限域运算测试")
    print("加法:", mod_add(80, 30, p))
    print("减法:", mod_sub(20, 30, p))
    print("乘法:", mod_mul(10, 20, p))
    print("除法:", mod_div(20, 5, p))
