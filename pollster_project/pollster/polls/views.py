from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .models import Choice, Question, Vote


def index(request):
    questions = Question.objects.order_by('-pub_date')[:5]
    return render(request, 'polls/index.html', {'latest_question_list': questions})


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    voted = request.user.is_authenticated and Vote.objects.filter(
        user=request.user, question=question
    ).exists()
    return render(request, 'polls/detail.html', {'question': question, 'voted': voted})


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    choices = question.choice_set.annotate(vote_count=Count('vote'))
    return render(request, 'polls/results.html', {'question': question, 'choices': choices})


@login_required
@require_POST
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, ValueError, Choice.DoesNotExist):
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "Please select a valid choice.",
        }, status=400)

    # The model's uniqueness constraint makes this safe against repeat submissions.
    Vote.objects.get_or_create(
        user=request.user,
        question=question,
        defaults={'choice': selected_choice},
    )
    return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))
