from django.http import HttpResponse, Http404
from django.shortcuts import render, get_object_or_404
from django.template import loader, context

from sondage.models import Question


# Create your views here.

def index(request):
    question_list = Question.objects.order_by("-pub_date")[:5]
    # output = ", ".join(q.question_text for q in question_list)
    # template = loader.get_template("sondage/index.html")
    context = {"question_list": question_list}
    return render(request, "sondage/index.html", context)

def detail(request, question_id):
    # try:
       # question = Question.objects.get(pk=question_id)
    # except Question.DoesNotExist:
      # raise Http404("La question n'existe pas")
    question = get_object_or_404(Question, pk=question_id)
    context = {"question": question}
    return render(request, "sondage/detail.html", context)

def results(request, question_id):
    return HttpResponse("Question result")

def vote(request, question_id):
    return HttpResponse("Vote")











