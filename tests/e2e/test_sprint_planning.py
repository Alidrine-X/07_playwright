# Testa att det går att se "Sprint planning"
import re

from playwright.sync_api import Page, expect

url = "https://lejonmanen.github.io/agile-helper/"

# Testscenario - steg som användare gör
def test_can_view_sprint_planning(page: Page):
    # surfa till sidan
    # klicka på knappen med texten "Första" - eller använd test-id
    # klicka på knappen med text som innehåller "Sprint planning"
    # testa att rubriken "Sprint planning" blir synlig

    page.goto(url, timeout=5000)

    first_button = page.get_by_test_id("btn-first")
    # expect(first_button).to_be_visible()
    # Vi behöver inte göra expect hela tiden!
    # Synligheten testas implicit när vi fortsätter använda locatorn.

    first_button.click()

    planning_button = page.get_by_role("button").get_by_text(re.compile("Sprint planning"))
    planning_button.click()

    heading = page.get_by_role("heading").get_by_text("Sprint planning")
    expect(heading).to_be_visible(timeout=100)


