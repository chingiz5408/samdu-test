from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Test, Question,Result_store
from .tasks import start_quiz_task
import openpyxl
import random
from django.utils import timezone

@login_required
def import_test(request):
    if request.method == "POST":
        test_id = request.POST.get("test_id")
        file = request.FILES.get("file")
        if not file:
            messages.error(request, "Fayl tanlanmagan!")
            return redirect(request.META.get('HTTP_REFERER'))

        if not file.name.endswith(('.xlsx', '.xls')):
            messages.error(request, "Faqat Excel fayl yuklang!")
            return redirect(request.META.get('HTTP_REFERER'))

        test = get_object_or_404(Test, id=test_id)

        try:
            wb = openpyxl.load_workbook(file)
            sheet = wb.active
            rows = list(sheet.iter_rows(values_only=True))[1:]
            created_count = 0
            skipped_count = 0
            existing_questions = set(
                Question.objects.filter(test=test)
                .values_list('text', flat=True)
            )
            print(existing_questions)
            excel_questions = set()

            for index, row in enumerate(rows, start=2):

                if len(row) != 6:
                    messages.error(
                        request,
                        f"{index}-qatorda format xato!"
                    )
                    return redirect(request.META.get('HTTP_REFERER'))

                if not row or not row[0]:
                    continue

                question_text = str(row[0]).strip()

                if question_text in existing_questions:
                    skipped_count += 1
                    continue
                if question_text in excel_questions:
                    skipped_count += 1
                    continue

                option_a = row[1]
                option_b = row[2]
                option_c = row[3]
                option_d = row[4]
                correct_answer = str(row[5]).upper()

                if correct_answer not in ['A', 'B', 'C', 'D']:
                    skipped_count += 1
                    messages.error(request, f"{index}-qatorda javob xato!")
                    return redirect(request.META.get('HTTP_REFERER'))

                Question.objects.create(
                    test=test,
                    text=question_text,
                    option_a=option_a,
                    option_b=option_b,
                    option_c=option_c,
                    option_d=option_d,
                    correct_answer=correct_answer
                )

                created_count += 1
                existing_questions.add(question_text)
                excel_questions.add(question_text)

            messages.success(
                request,
                f"{created_count} ta yuklandi, "
                f"{skipped_count} ta skip qilindi!"
            )

        except Exception as e:
            print(e)
            messages.error(request, f"Xatolik: {str(e)}")

        return redirect(request.META.get('HTTP_REFERER'))

    return redirect('/')

@login_required
def create_test(request):
    if request.method == "POST":
        title = request.POST.get("title")
        duration_minutes = request.POST.get("duration_seconds")
        
        
        if not title or not duration_minutes:
            print("Test nomi yoki davomi bo'sh!")
            messages.error(request, "Test nomi yoki davomi bo'sh!")
            return redirect(request.META.get('HTTP_REFERER'))
        print("Test nomi va davomi to'liq!")
        try:
            test = Test.objects.create(
                teacher=request.user,
                title=title,
                duration_minutes=duration_minutes,
                is_active=False
            )
            print(f"Test yaratildi: {test.title}")
            messages.success(request, f"Test muvaffaqiyatli yaratildi!")
        except Exception as e:
            print(e)
            messages.error(request, f"Xatolik: {str(e)}")
        
        return redirect(request.META.get('HTTP_REFERER'))
    
    return redirect('accaunt:testlar')

@login_required
def test_detail(request,test_id):
    test=Test.objects.get(id=test_id)
    questions=Question.objects.filter(test=test)
    context={
        "test":test,
        "questions":questions
    }
    return render(request,'teacher/test_detail.html',context)   

@login_required
def question_detail(request,question_id):
    question=Question.objects.get(id=question_id)
    context={
        "question":question
    }
    return render(request,'teacher/question_detail.html',context)

@login_required
def edit_question(request,question_id):
    question = get_object_or_404(Question, id=question_id)
    if request.method == "POST":
        question.text = request.POST.get("text")
        question.option_a = request.POST.get("option_a")
        question.option_b = request.POST.get("option_b")
        question.option_c = request.POST.get("option_c")
        question.option_d = request.POST.get("option_d")
        question.correct_answer = request.POST.get("correct_answer")
        question.save()
        return redirect('test_app:test_detail',question.test.id)
    
    return redirect('test_app:test_detail',question.test.id)

@login_required
def delete_question(request,question_id):
    question=Question.objects.get(id=question_id)
    question.delete()
    return redirect('test_app:test_detail',question.test.id)

@login_required
def activate_test(request,test_id):
    test=Test.objects.get(id=test_id)
    test.is_active=True
    test.idintifire=str(random.randint(10000, 99999))
    test.save()
    messages.success(request, f"Test muvaffaqiyatli faollashtirildi!")
    return redirect('accaunt:testlar')

@login_required
def start_test(request,test_id):
    test=Test.objects.get(id=test_id)
    test.is_begin=True
    test.save()
    result=Result_store.objects.create(test=test)

    result.save()
    start_quiz_task.delay(test.id)
    messages.success(request, f"Test muvaffaqiyatli boshlandi!")
    return redirect('accaunt:testlar')

@login_required
def stop_test(request,test_id):
    test=Test.objects.get(id=test_id)
    test.is_begin=False
    test.is_active=False
    test.end_time=timezone.now()
    test.save()
    return redirect('accaunt:testlar')

@login_required
def deactivate_test(request,test_id):
    test=Test.objects.get(id=test_id)
    result=Result_store.objects.filter(test=test,end_time=None)
    result.delete()
    test.is_active=False
    test.is_begin=False
    test.idintifire=None
    test.save()
    messages.success(request, f"Test muvaffaqiyatli to'xtatildi!")
    return redirect('accaunt:testlar')