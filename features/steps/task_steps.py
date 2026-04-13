from behave import given, when, then
from playwright.sync_api import sync_playwright

# ── STEP 1: Navigate to the app ──────────────────────────────────
@given('the user navigates to "{url}"')
def step_navigate(context, url):
    context.playwright = sync_playwright().start()
    # TIP: Change headless=True to headless=False to see the browser pop up!
    context.browser = context.playwright.chromium.launch(headless=True)
    context.page = context.browser.new_page()
    context.page.goto(url)

# ── STEP 2: Confirm we are on the task list page ─────────────────
@given("the user is on the task list page")
def step_on_page(context):
    # Selector: #task-list
    context.page.wait_for_selector("#task-list")

# ── STEP 3: Add a task ───────────────────────────────────────────
@when('the user adds a task "{task_title}"')
def step_add_task(context, task_title):
    # Selectors: #task-input and #add-btn
    context.page.fill("#task-input", task_title)
    context.page.click("#add-btn")

# ── STEP 4: Submit the form with no text typed ───────────────────
@when("the user submits an empty task")
def step_empty_task(context):
    context.page.fill("#task-input", "")
    context.page.click("#add-btn")

# ── STEP 5: Verify the task appears in the list ──────────────────
@then('the task list should contain "{task_title}"')
def step_check_list(context, task_title):
    context.page.wait_for_selector("#task-list")
    # Selector: #task-list
    list_text = context.page.text_content("#task-list")
    assert task_title in list_text, \
        f"Expected '{task_title}' in list but got: {list_text}"

# ── STEP 6: Verify an error message is shown ─────────────────────
@then('an error message "{message}" should be displayed')
def step_check_error(context, message):
    # Selector: #error-msg
    context.page.wait_for_selector("#error-msg")
    error_text = context.page.text_content("#error-msg")
    assert message in error_text, \
        f"Expected error '{message}' but got: {error_text}"