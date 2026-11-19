# =======================================
# 2026年10月29日
# Copyright ComicPython Workstation 2010-2026 All Rights Reserved
# =======================================
class_num = 57
avg_salary = 16781
message = "Python 大数据学科,北京%s期,毕业平均工资%s" % (class_num, avg_salary)

bbeb = "巴布尔本"
bbeb1 = "奔波儿灞"
age = 30
text = "%s 今年%s岁,明年%s岁 " % (bbeb, age, age + 1)

chat1 = ""
chat2 = ""
chat3 = ""

if __name__ == '__main__':
    print(
        "Copyright ComicPython Workstation 2010-2026 All Rights Reserved \n------------------------------------------------------------------------------- \n")
    print(message)

    print("\n-----------------------------------------------------")
    print("第一题")
    print("-----------------------------------------------------")
    print(text)
    print("-----------------------------------------------------")

    print("\n-----------------------------------------------------")
    print("第二题")
    print("-----------------------------------------------------")
    fish = 10000

    print(f"{bbeb}说: ")
    print(f"{bbeb1}说: ")
    print(f"{bbeb}说: ")
    print(f"{bbeb1}说: %.2f 条鱼" % fish)

    print("-----------------------------------------------------")
