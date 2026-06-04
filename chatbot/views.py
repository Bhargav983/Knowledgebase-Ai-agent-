from django.shortcuts import render

from .gemini_agent import ask_company_agent


def home(request):

    answer = ""

    if request.method == "POST":

        question = request.POST.get("question")

        answer = ask_company_agent(question)

    return render(
        request,
        "chatbot/home.html",
        {"answer": answer}
    )
