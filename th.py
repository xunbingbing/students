import os

from ai_service import review_student
from student_manager import (
    add_student,
    calculate_average,
    delete_student,
    find_student,
    get_average,
    get_student,
    load_data,
    save_data,
    show_students,
    update_student,
)

student_list = load_data()



def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("按回车键返回菜单...")

while True:
    clear_screen()
    print("---- 学生成绩管理系统 ----")
    print("1. 录入学生")
    print("2. 打印全部学生")
    print("3. 计算平均分")
    print("4. 删除学生")
    print("5. 查找学生")
    print("6. 修改成绩")
    print("7. AI点评")
    print("q. 退出系统")
    choice = input("请选择操作： ")
    if choice == "1":
        add_student(student_list)
    elif choice == "2":
        show_students(student_list)
    elif choice == "3":
        calculate_average(student_list)
    elif choice == "4":
        delete_student(student_list)
    elif choice == "5":
        find_student(student_list)
    elif choice == "6":
        update_student(student_list)
    elif choice == "7":
        name = input("请输入学生姓名：")
        student = get_student(student_list, name)
        if student is None:
            print(f"未找到学生：{name}")
        else:
            print("AI 正在思考……")
            text = review_student(student.name, student.score, get_average(student_list))
            print(text)
    elif choice == "q":
        print("退出系统")
        save_data(student_list)
        break
    else:
        print("输入错误，请重新选择！")
    pause()