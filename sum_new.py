"""
sum_new.py — calc_sum 优化版本
===============================
在 test.py 原始 calc_sum 基础上增加：
  - 完整的 docstring 注释
  - 参数类型校验（仅允许 int / float）
  - 布尔值显式拒绝（bool 是 int 的子类，需特殊处理）
  - 清晰的异常捕获与错误信息
"""

import numbers


def calc_sum(a, b):
    """计算两个数值之和。

    对原始 calc_sum 的优化：
      1. 限制 a、b 必须为 int 或 float 类型，避免字符串拼接、列表合并等非预期行为。
      2. 显式拒绝 bool 类型（bool 是 int 的子类），防止 True/False 当作数字参与运算。
      3. 捕获并包装异常，返回包含参数信息的友好错误提示。

    Args:
        a: 第一个加数，必须为 int 或 float 类型。
        b: 第二个加数，必须为 int 或 float 类型。

    Returns:
        int 或 float: a 与 b 的和。

    Raises:
        TypeError: 当 a 或 b 不是 int/float 类型时抛出，错误信息包含具体参数值。

    Examples:
        >>> calc_sum(3, 5)
        8
        >>> calc_sum(2.5, 3.5)
        6.0
        >>> calc_sum(1, 2)
        3
    """
    # ---- 参数校验 ----
    # 使用 numbers.Real 判断是否为实数类型（int / float），同时利用 type() 排除 bool
    # 原因：bool 在 Python 中是 int 的子类，isinstance(True, int) 返回 True，
    #       但业务上不应将 True/False 当作数字参与求和，因此用 type() 精确排除。
    if not isinstance(a, numbers.Real) or type(a) is bool:
        raise TypeError(
            f"calc_sum 参数错误: a={a!r} (类型: {type(a).__name__})。"
            f"原因: calc_sum 只支持 int 或 float 类型参数"
        )

    if not isinstance(b, numbers.Real) or type(b) is bool:
        raise TypeError(
            f"calc_sum 参数错误: b={b!r} (类型: {type(b).__name__})。"
            f"原因: calc_sum 只支持 int 或 float 类型参数"
        )

    # ---- 执行加法 ----
    # 校验通过后直接执行加法，Python 内置的 + 运算符会正确处理 int/float 的混合运算。
    # 极端情况（如极大数溢出）会由 Python 解释器自动处理，无需额外防护。
    try:
        return a + b
    except Exception as exc:
        # 理论上参数校验已覆盖所有异常场景，此处作为兜底安全网
        raise RuntimeError(
            f"calc_sum 执行加法时发生意外错误: a={a!r}, b={b!r}。"
            f"原始异常: {type(exc).__name__}: {exc}"
        ) from exc