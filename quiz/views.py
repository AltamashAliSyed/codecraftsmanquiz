from django.shortcuts import render
from reportlab.pdfgen import canvas
from django.http import HttpResponse
# Create your views here.
from . models import Question
from .models import Week
from .models import QuizResult
from accounts.decorators import login_required_custom

@login_required_custom
def quiz(request,week_id):
    week = Week.objects.get(id=week_id)
    questions = Question.objects.filter(week=week)

    if request.method == "POST":

        score = 0
        results = []
        answers_data = []

        for question in questions:

            selected = request.POST.get(str(question.id))

            correct = selected == question.correct_answer

            if correct:
                score += 1

            results.append({
                "question": question.question,
                "selected": selected,
                "correct_answer": question.correct_answer,
                "correct": correct,
                "explanation": question.explanation
            })

            answers_data.append({
                "question": question.question,
                "selected": selected,
                "correct_answer": question.correct_answer,
                "explanation": question.explanation
            })
            
            QuizResult.objects.update_or_create(

            user=request.user,

            week=week,

            defaults={

                "score": score,

                "total":
                questions.count()
            }
            )

       
        request.session["results"] = results
        request.session["answers_data"] = answers_data
        request.session["score"] = score
        request.session["total"] = questions.count()

        return render(
            request,
            "result.html",
            {
                "score": score,
                "total": questions.count(),
                "results": results
            }
        )

    return render(
        request,
        "quiz.html",
        {"questions": questions}
    )

@login_required_custom
def download_pdf(request):

    response = HttpResponse(
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        'attachment; filename="quiz_report.pdf"'
    )

    pdf = canvas.Canvas(response)

    pdf.setTitle("Quiz Report")

    score = request.session.get("score", 0)
    total = request.session.get("total", 0)

    pdf.drawString(50, 800, "Weekly Quiz Report")
    pdf.drawString(50, 780, f"User: {request.user.username}")
    pdf.drawString(50, 760, f"Score: {score}/{total}")

    y = 720

    answers = request.session.get("answers_data", [])

    for item in answers:

        pdf.drawString(
            50,
            y,
            f"Question: {item['question']}"
        )

        y -= 20

        pdf.drawString(
            70,
            y,
            f"Your Answer: {item['selected']}"
        )

        y -= 20

        pdf.drawString(
            70,
            y,
            f"Correct Answer: {item['correct_answer']}"
        )

        y -= 20

        pdf.drawString(
            70,
            y,
            f"Explanation: {item['explanation']}"
        )

        y -= 40

        if y < 100:
            pdf.showPage()
            y = 800

    pdf.save()

    return response