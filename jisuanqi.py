from ctypes import HRESULT

from functools import total_ordering

from operator import ifloordiv

import re

def strip_leding_zeros(s:str)-> str:
    s =s.lstrip("0")
    return s if s !=''else "0"

def add_ads(a:str,b:str)-> str:
    max_len=max(len(a),len(b))
    a=a.zfill(max_len)
    b=b.zfill(max_len)
    carry=0
    res=[]
    for i in range(max_len-1,-1,-1):
        s=int(a[i])+int(b[i])+carry
        carry=s%10
        res.append(str(s %10))
    if carry:
        res.append(str(carry))
    return ''.join(res[::-1])

def subtract_ads(a:str,b:str)-> str:
    max_len=max(len(a),len(b))
    a=a.zfill(max_len)
    b=b.zfill(max_len)
    borrow=0
    res=[]
    for i in range(max_len-1,-1,-1):
        cur=int(a[i])-int(b[i])-borrow
        if cur<0:
            cur=10
            borrow=1
        else:
            borrow=0
        res.append(str(cur))
    return strip_leading_zeros(''.join(res[::-1]))

def cmp_abs(a:str,b:str)-> int:
    a=strip_leding_zeros(a)
    b=strip_leding_zeros(b)
    if len(a)>len(b):return 1
    if len(a)<len(b):return -1
    if a>b:return 1
    if b>a:return -1
    return 0

def add_signed(a:str,b:str)-> str:
    a_sign='-'if a.startswith('-') else '+'
    b_sign='-'if b.startswith('-') else '+'
    a_abs= a[1:] if a_sign == '-' else a
    b_abs= b[1:] if b_sign == '-' else b
    a_abs=strip_leding_zeros(a_abs)
    b_abs=strip_leding_zeros(b_abs)

    if a_sign==b_sign:
        res_abd=add_ads(a_abs,b_abs)
        if res_abs=='0':
            return '0'
        return ('-'if a_sign =='_' else '' )+res_abs
    else:
        cmp=cmp_abs(a_abs,b_abs)
        if cmp==0:
            return '0'
        if cmp>0:
            res_abs=subtract_ads(a_abs,b_abs)
            return('-'if res_abs=='0' else '')+res_abs
        else:
            res_abs=subtract_ads(a_abs,b_abs)
            return('-'if res_abs=='0' else '')+res_abs

def eval_addsub_expression(expr: str) -> str:
    """
    计算只含有 + 和 - 的表达式
    """
    s = expr.replace(' ', '')
    if s == '':
        raise ValueError("空表达式。")


    if not re.fullmatch(r'[+-]?\d+(?:[+-]\d+)*', s):
        raise ValueError("表达式格式不支持。只能包含整数、+、-")


    tokens = re.findall(r'[+-]?\d+', s)

    # 累加计算
    total = tokens[0]
    for t in tokens[1:]:
        total = add_signed(total, t)
    return total


def pretty_print(sig_num:str)-> str:

    if sig_num=='-0':
        return '0'
        return sig_num
def repl():
    print("计算器（只支持 + 和 -，输入 exit 或 quit 退出）")
    try:
        while True:
            s = input(">>> ").strip()
            if s.lower() in ('exit', 'quit'):
                print("再见")
                break
            if s == '':
                continue
            try:
                result = eval_addsub_expression(s)
                print(pretty_print(result))
            except Exception as e:
                print("输入错误：", e)
    except KeyboardInterrupt:
        print("\n已中断，退出。")



if __name__ == '__main__':
    repl()
