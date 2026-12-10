# coding = UTF-8
# =============================================
# Copyright ComicPython Workstation 2010 ~ 2026
# 2026-11-19 字符串格式化
# =============================================

"""
身高 length: input()
"""

if __name__ == '__main__':
    print(
        "Copyright ComicPython Workstation 2010-2026 All Rights Reserved "
        "\n------------------------------------------------------------------------------- \n")
    length = int(input("输入身高: "))
    float_length = float(input("输入带小数的身高: "))

    print("length宽度限制5,结果是:%5d " % length)
    print("length宽度限制5,结果是:%1d \n" % length)

    print("length宽度限制7,小数精度2,结果: %7.2f " % float_length)
    print("length宽度无限制,小数精度2,结果: %.2f " % float_length)
