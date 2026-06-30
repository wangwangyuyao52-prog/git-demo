from numbers import Number


def calc_sum(a, b):
    """
    计算两个数字的和。

    参数:
        a: 第一个数字，支持 int、float 等数字类型。
        b: 第二个数字，支持 int、float 等数字类型。

    返回:
        两个数字相加后的结果。

    异常:
        TypeError: 当输入不是数字类型，或加法运算失败时抛出。
    """
    try:
        # 先校验入参类型，避免字符串拼接、列表合并等非预期行为。
        if not isinstance(a, Number) or not isinstance(b, Number):
            raise TypeError("calc_sum 只支持数字类型参数")

        # 执行加法计算。
        return a + b

    except TypeError as exc:
        # 捕获类型错误，并补充参数信息，方便定位调用方传参问题。
        raise TypeError(
            f"calc_sum 参数错误: a={a!r}, b={b!r}。原因: {exc}"
        ) from exc
    except Exception as exc:
        # 捕获其他未知异常，避免错误信息丢失。
        raise RuntimeError(
            f"calc_sum 计算失败: a={a!r}, b={b!r}。原因: {exc}"
        ) from exc
