from clients.errors_schema import InternalErrorsResponseSchema
from clients.exercises.exercises_schema import CreateExerciseRequestSchema, CreateExerciseResponseSchema, \
    GetExerciseResponseSchema, ExerciseSchema, UpdateExerciseRequestSchema, UpdateExerciseResponseSchema, \
    GetExercisesResponseSchema
from tools.assertions.base import assert_equal, assert_length
from tools.assertions.errors import assert_internal_error_response


def assert_create_exercise_response(
        request: CreateExerciseRequestSchema,
        response: CreateExerciseResponseSchema
):
    """
    Проверяет, что ответ на создание упражнения соответствует данным из запроса.

    :param request: Исходный запрос на создание упражнения.
    :param response: Ответ API с данными созданного упражнения.
    :raises AssertionError: Если хотя бы одно поле не совпадает.
    """
    assert_equal(response.exercise.title, request.title, "title")
    assert_equal(response.exercise.course_id, request.course_id, "courseId")
    assert_equal(response.exercise.max_score, request.max_score, "maxScore")
    assert_equal(response.exercise.min_score, request.min_score, "minScore")
    assert_equal(response.exercise.order_index, request.order_index, "orderIndex")
    assert_equal(response.exercise.description, request.description, "description")
    assert_equal(response.exercise.estimated_time, request.estimated_time, "estimatedTime")

def assert_exercise(
        actual: ExerciseSchema,
        expected: ExerciseSchema
):
    """
    Проверяет, что фактические данные упражнения соответствуют ожидаемым.

    :param actual: Фактические данные упражнения.
    :param expected: Ожидаемые данные упражнения.
    :raises AssertionError: Если хотя бы одно поле не совпадает.
    """
    assert_equal(actual.id, expected.id, name= 'id')
    assert_equal(actual.title, expected.title, name= 'title')
    assert_equal(actual.course_id, expected.course_id, name='course_id')
    assert_equal(actual.max_score, expected.max_score, name='max_score')
    assert_equal(actual.min_score, expected.min_score, name='min_score')
    assert_equal(actual.order_index, expected.order_index, name='order_index')
    assert_equal(actual.description, expected.description, name='description')
    assert_equal(actual.estimated_time, expected.estimated_time, name='estimated_time')

def assert_get_exercise_response(
        create_exercise_response: CreateExerciseResponseSchema,
        get_exercise_response: GetExerciseResponseSchema
):
    assert_exercise(create_exercise_response.exercise, get_exercise_response.exercise)

def assert_update_exercise_response(
        request: UpdateExerciseRequestSchema,
        response: UpdateExerciseResponseSchema
):
    """
    Проверяет, что ответ на обновление задания соответствует данным из запроса.

    :param request: Исходный запрос на обновление задания.
    :param response: Ответ API с обновленными данными задания.
    :raises AssertionError: Если хотя бы одно поле не совпадает.
    """
    assert_equal(request.title, response.exercise.title, name = "title")
    assert_equal(request.max_score, response.exercise.max_score, name = "max_score")
    assert_equal(request.min_score, response.exercise.min_score, name = "min_score")
    assert_equal(request.order_index, response.exercise.order_index, name = "order_index")
    assert_equal(request.description, response.exercise.description, name = "description")
    assert_equal(request.estimated_time, response.exercise.estimated_time, name = "estimated_time")

def assert_exercise_not_found_response(
    actual: InternalErrorsResponseSchema
):
    """
    Функция для проверки ошибки, если упражнение не найдено на сервере.

    :param actual: Фактический ответ.
    :raises AssertionError: Если фактический ответ не соответствует ошибке "Exercise not found"
    """
    expected = InternalErrorsResponseSchema(details="Exercise not found")
    assert_internal_error_response(actual, expected)

def assert_get_exercises_response(
    get_exercises_response: GetExercisesResponseSchema,
    create_exercise_responses: list[CreateExerciseResponseSchema]
):
    """
    Проверяет, что ответ на получение списка заданий соответствует ответам на их создание.

    :param get_exercises_response: Ответ API при запросе списка заданий.
    :param create_exercise_responses: Список API ответов при создании заданий.
    :raises AssertionError: Если данные заданий не совпадают.
    """
    assert_length(get_exercises_response.exercises, create_exercise_responses, "exercises")

    for index, create_exercise_response in enumerate(create_exercise_responses):
        assert_exercise(get_exercises_response.exercises[index], create_exercise_response.exercise)

