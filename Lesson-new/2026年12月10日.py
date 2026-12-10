# coding = UTF-8
# =============================================
# Copyright ComicPython Workstation 2010 ~ 2026
# 2026-12-10 if,else
# =============================================

import random

if __name__ == '__main__':
    print(
        "Copyright ComicPython Workstation 2010-2026 All Rights Reserved "
        "\n------------------------------------------------------------------------------- \n")

    num = random.randint(1, 10)
    # num = 5
    if int(input("输入数字: ")) == num:
        print("一次猜中! 完美")
        exit(0)
    elif int(input("第一次猜错了,再来一次: ")) == num:
        print("正确")
        exit(0)
    elif int(input("还是不对,最后一次: ")) == num:
        print("正确 极限!")
        exit(0)
    else:
        print(f"失败,正确数字是{num}")
        print("Traceback (most recent call last):")  # 注意这句话可以触发 使用AI解释
        print("  File “E:/Python/Lesson-new/2026年12月10日.py“, line 15, in <module>")
        print("    if int(input(‘输入数字: ’)) == num:")
        print("StoryKill: FAIL:num_was_not_correct")
        exit(1)
