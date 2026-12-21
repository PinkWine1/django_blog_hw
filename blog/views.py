from django.shortcuts import render

BLOG_NAME = "blog_HW_41"
DESCRIPTION = "Проверка работоспособности"
AUTHOR = {"name": "Валентин", "role" : "Создатель этого шедевра"}
PROJECT_NAME = "about_HW_41"
AUTHOR_FOR_ABOUT_FUNC = "Тут должно было быть мое имя))"
PROJECT_GOAL = ["Выполнение ДЗ", "Создание первого django блога", "Разбор по хлебным крошкам"]



def index(request):
    context = {
        "blog_name" : BLOG_NAME,
        "description" : DESCRIPTION,
        "author": AUTHOR,
        "tags": ["django", "python", "blog"],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "project_name": PROJECT_NAME,
        "author_for_about_func": AUTHOR_FOR_ABOUT_FUNC,
        "project_goal": PROJECT_GOAL
    }
    return render(request, "blog/about.html", context)