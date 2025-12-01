# palindrome.py

def is_palindrome(text: str) -> bool:
    """
    判断一个字符串是否为回文。

    回文是指正读和反读都一样的字符串。
    此函数会忽略大小写、空格和非字母数字字符。

    :param text: 需要判断的字符串
    :return: 如果是回文则返回 True，否则返回 False
    """
    # 处理空字符串的情况
    if not text:
        return False

    # 过滤掉非字母数字的字符，并转换为小写
    filtered_text = ''.join(char.lower() for char in text if char.isalnum())

    # 处理过滤后为空的情况（例如输入"!!!")
    if not filtered_text:
        return False

    # 判断过滤后的字符串是否与其反转字符串相等
    return filtered_text == filtered_text[::-1]