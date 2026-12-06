import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.courses
def test_empty_courses_list(chromium_page_with_state: Page):
    chromium_page_with_state.goto(
        "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses"
    )

    courses = chromium_page_with_state.get_by_test_id("courses-list-toolbar-title-text")
    expect(courses).to_be_visible()
    expect(courses).to_have_text("Courses")

    icon = chromium_page_with_state.get_by_test_id("courses-list-empty-view-icon")
    expect(icon).to_be_visible()

    result = chromium_page_with_state.get_by_test_id("courses-list-empty-view-title-text")
    expect(result).to_be_visible()
    expect(result).to_have_text("There is no results")

    result_text = chromium_page_with_state.get_by_test_id(
        "courses-list-empty-view-description-text"
    )
    expect(result_text).to_be_visible()
    expect(result_text).to_have_text(
        "Results from the load test pipeline will be displayed here"
    )