from http import HTTPStatus

import pytest
import allure

from tools.allure.epics import AllureEpic
from tools.allure.features import AllureFeature
from tools.allure.stories import AllureStories
from tools.allure.tags import AllureTags
from clients.errors_schema import InternalErrorsResponseSchema
from clients.exercises.exercises_client import ExercisesClient
from clients.exercises.exercises_schema import CreateExerciseRequestSchema, CreateExerciseResponseSchema, \
    GetExerciseResponseSchema, UpdateExerciseRequestSchema, UpdateExerciseResponseSchema, GetExercisesQuerySchema, \
    GetExercisesResponseSchema
from fixtures.courses import CourseFixture
from fixtures.exercises import ExerciseFixture, exercises_client
from tools.assertions.base import assert_status_code
from tools.assertions.exercises import assert_create_exercise_response, assert_get_exercise_response, \
    assert_update_exercise_response, assert_exercise_not_found_response, assert_get_exercises_response
from tools.assertions.schema import validate_json_schema
from allure_commons.types import Severity


@pytest.mark.exercises
@pytest.mark.regression
@allure.tag(AllureTags.REGRESSION, AllureTags.EXERCISES)
@allure.epic(AllureEpic.LMS)
@allure.feature(AllureFeature.EXERCISES)
class TestExercises:
    @allure.title("Create exercise")
    @allure.tag(AllureTags.CREATE_ENTITY)
    @allure.story(AllureStories.CREATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_create_exercise(
            self,
            function_course: CourseFixture,
            exercises_client: ExercisesClient
    ):
        request= CreateExerciseRequestSchema(course_id=function_course.response.course.id)
        response = exercises_client.create_exercise_api(request)
        response_data = CreateExerciseResponseSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_create_exercise_response(request, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())

    @allure.title("Get exercise")
    @allure.tag(AllureTags.GET_ENTITY)
    @allure.story(AllureStories.GET_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_get_exercise(
            self,
            function_exercise: ExerciseFixture,
            exercises_client: ExercisesClient
    ):
        response = exercises_client.get_exercise_api(function_exercise.response.exercise.id)
        response_data = GetExerciseResponseSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_get_exercise_response(function_exercise.response, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())

    @allure.title("Update exercise")
    @allure.tag(AllureTags.UPDATE_ENTITY)
    @allure.story(AllureStories.UPDATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_update_exercise(
            self,
            function_exercise: ExerciseFixture,
            exercises_client: ExercisesClient
    ):
        request = UpdateExerciseRequestSchema()
        response = exercises_client.update_exercise_api(function_exercise.response.exercise.id, request)
        response_data = UpdateExerciseResponseSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_update_exercise_response(request, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())

    @allure.title("Delete exercise")
    @allure.tag(AllureTags.DELETE_ENTITY)
    @allure.story(AllureStories.DELETE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_delete_exercise(
            self,
            function_exercise: ExerciseFixture,
            exercises_client: ExercisesClient
    ):
        delete_response = exercises_client.delete_exercise_api(function_exercise.response.exercise.id)
        assert_status_code(delete_response.status_code, HTTPStatus.OK)

        get_deleted_exercise = exercises_client.get_exercise_api(function_exercise.response.exercise.id)
        get_deleted_exercise_data = InternalErrorsResponseSchema.model_validate_json(get_deleted_exercise.text)

        assert_status_code(get_deleted_exercise.status_code, HTTPStatus.NOT_FOUND)
        assert_exercise_not_found_response(get_deleted_exercise_data)

        validate_json_schema(get_deleted_exercise.json(), get_deleted_exercise_data.model_json_schema())

    @allure.title("Get exercises")
    @allure.tag(AllureTags.GET_ENTITIES)
    @allure.story(AllureStories.GET_ENTITIES)
    @allure.severity(Severity.BLOCKER)
    def test_get_exercises(
            self,
            exercises_client: ExercisesClient,
            function_course: CourseFixture,
            function_exercise: ExerciseFixture
    ):
        query = GetExercisesQuerySchema(course_id = function_course.response.course.id)
        response = exercises_client.get_exercises_api(query)
        response_data =  GetExercisesResponseSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_get_exercises_response(response_data, [function_exercise.response])

        validate_json_schema(response.json(), response_data.model_json_schema())

