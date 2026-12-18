# coding=utf-8
# =============================================
# Copyright ComicPython Workstation 2010 ~ 2026
# 2026-12-17 while
# =============================================

if __name__ == '__main__':
    print(
        "Copyright ComicPython Workstation 2010-2027 All Rights Reserved "
        "\n------------------------------------------------------------------------------- \n")

    # ================================
    # 第一部分 1+2+...+100=?
    # ================================
    print("================================\n第一部分 1+2+...+100=?\n================================")
    i = 1
    sunn = 0

    while i<=100:
        sunn += i
        i+=1

    print(f"1+2+...+100 的值是: {sunn}")

    # ================================
    # 第二部分 猜数字
    # ================================
    print("================================\n第二部分 猜数字\n================================")
    import random
    num=random.randint(1,100)
    count = 1
    while True:
        try:
            print(f"---第{count}次尝试---")
            question = int(input("输入数字: "))
            count += 1
            if num == question:
                print(f"成功! 次数{count}")
                break
            elif question == 000:
                print("退出代码触发! 正在跳出循环...")
                break
            elif question >= num:
                print("数字大了")
            elif question <= num:
                print("数字小了")
        except ValueError:
            print("[ERR]输入的内容错误!")

    # ================================
    # 第三部分 九九乘法表
    # ================================
    print("================================\n第三部分 九九乘法表\n================================")
    val1 = 1
    while val1 <= 9:
        val2 = 1
        while val2 <= val1:
            print(f"{val1}*{val2}={val1*val2}\t",end='')
            val2 += 1
        val1 += 1
        print()
