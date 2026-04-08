from celery import shared_task
from .models import Test, Question
import redis, json, os

r = redis.Redis(
    host="redis",
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True
)

@shared_task
def start_quiz_task(test_id):
    test = Test.objects.get(id=test_id)
    questions = Question.objects.filter(test=test)
    chat_ids = [5559886523, 6803417536]
    interval = int(test.duration_minutes)
    question_count = questions.count()

    if question_count == 0:
        return

    for index, q in enumerate(questions):
        send_question_task.apply_async(
            args=[q.id, chat_ids],
            countdown=index * interval
        )

@shared_task
def send_question_task(question_id, chat_ids):
    q = Question.objects.get(id=question_id)

    options = [
        q.option_a,
        q.option_b,
        q.option_c,
        q.option_d
    ]

    correct_index = ["A", "B", "C", "D"].index(q.correct_answer)

    for chat_id in chat_ids:
        r.lpush("bot_queue", json.dumps({
            "type": "quiz",
            "chat_id": chat_id,
            "question": q.text,
            "options": options,
            "correct_option_id": correct_index
        }))