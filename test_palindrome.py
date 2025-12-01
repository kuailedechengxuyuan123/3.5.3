# test_palindrome.py

import pytest
from palindrome import is_palindrome

def test_palindrome_basic_true():
    """测试基本的回文，预期返回 True"""
    assert is_palindrome("level") is True
    assert is_palindrome("Racecar") is True # 包含大写字母

def test_palindrome_basic_false():
    """测试基本的非回文，预期返回 False"""
    assert is_palindrome("hello") is False
    assert is_palindrome("python") is False

def test_palindrome_with_special_characters():
    """测试包含空格和标点符号的回文"""
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Madam, in Eden, I'm Adam.") is True

def test_palindrome_boundary_cases():
    """测试边界情况"""
    assert is_palindrome("") is False  # 空字符串
    assert is_palindrome("a") is True   # 单个字符
    assert is_palindrome("ab") is False # 两个不同的字符
    assert is_palindrome("aa") is True  # 两个相同的字符
    assert is_palindrome("!!!") is False # 全是特殊字符

def test_palindrome_mixed_types():
    """测试混合类型的字符串（虽然函数参数是str，但可以测试边缘输入）"""
    # 注意：函数参数是 str，所以这些测试只是为了展示，实际不会这样调用
    with pytest.raises(TypeError):
        is_palindrome(123) # 如果传入非字符串，会报错，但我们的函数没处理，这是设计选择