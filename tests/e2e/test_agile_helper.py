# Öva på user stories
import re

from playwright.sync_api import Page, expect

url = "https://lejonmanen.github.io/agile-helper/"

# User Story-1
# Som en användare, vill jag se mötet "Sprint planning" som utspelar
# sig första dagen på en sprint, så att jag vet vad jag ska göra på mötet.
#
# Scenario-1:
# Navigera till webbsidan https://lejonmanen.github.io/agile-helper/
# Klicka på knappen med texten "First"
# Klicka på knappen vars text innehåller "Sprint planning"
# Kontrollera att ett <dialog> element visas på sidan, som innehåller en rubrik med texten "Sprint planning"

# Playwright-1
def test_sprint_planning(page: Page):
    page.goto(url, timeout=5000)
    first_button = page.get_by_test_id("btn-first")
    first_button.click()

    # klicka på knappen med text som innehåller "Sprint planning"
    planning_button = page.get_by_role("button").get_by_text(re.compile("Sprint planning"))
    planning_button.click()

    # testa att rubriken "Sprint planning" blir synlig
    heading = page.get_by_role("heading").get_by_text("Sprint planning")
    expect(heading).to_be_visible(timeout=100)

# User Story-2
# Som en användare, vill jag se mötet "Daily standup" som utspelar
# sig varje dagen i en sprint, så att jag vet hur jag ska förbereda mig.
#
# Scenario-2:
# Navigera till webbsidan https://lejonmanen.github.io/agile-helper/
# Klicka på knappen med texten "First"
# Klicka på knappen vars text innehåller "Daily standup"
# Kontrollera att ett <dialog> element visas på sidan, som innehåller en rubrik med texten "Daily standup"

# Playwright-2
def test_daily_standup(page: Page):
    page.goto(url, timeout=5000)
    first_button = page.get_by_test_id("btn-first")
    first_button.click()

    # klicka på knappen med text som innehåller "Daily standup"
    planning_button = page.get_by_role("button").get_by_text(re.compile("Daily standup"))
    planning_button.click()

    # testa att rubriken "Sprint planning" blir synlig
    heading = page.get_by_role("heading").get_by_text("Daily standup")
    expect(heading).to_be_visible(timeout=100)

# User Story-3
# Som en scrum master, vill jag se att tiden startar när jag klickar
# på knappen "Börja mötet", så att vi kan se hur lång tid vi har kvar.
#
# Scenario-3:
# Navigera till webbsidan https://lejonmanen.github.io/agile-helper/
# Klicka på knappen med texten "First"
# Klicka på knappen vars text innehåller "Daily standup"
# Klicka på knappen vars text innehåller "Börja mötet"
# Kontrollera att klockan efter texten Tid kvar, startar

# Playwright-3
def test_daily_standup_start(page: Page):
    page.goto(url, timeout=5000)
    first_button = page.get_by_test_id("btn-first")
    first_button.click()

    # klicka på knappen med text som innehåller "Daily standup"
    planning_button = page.get_by_role("button").get_by_text(re.compile("Daily standup"))
    planning_button.click()

    # klicka på knappen med text som innehåller "Börja mötet"
    start_button = page.get_by_role("button").get_by_text(re.compile("Börja mötet"))
    start_button.click()

    # testa att tiden startar när man klickar på knappen, hur gör man det?
    # Hitta span-elementet inuti stycket med texten "Tid kvar:"
    timer = page.locator("p", has_text="Tid kvar:").locator("span")

    # Verifiera tidsformatet
    expect(timer).to_have_text(re.compile(r"\d{1,2}:\d{2}"))

    # text_content(): Hämtar strängen som står i elementet just nu (t.ex. "10:00")
    start_tid = timer.text_content()

    # wait_for_timeout(1100): Pausar testet kort så att klockan hinner ticka ner en sekund. (1100 ms)
    page.wait_for_timeout(1100)

    # kontrollera att tiden inte längre är densamma
    expect(timer).not_to_have_text(start_tid)

    # Verifiera nya tidsformatet
    expect(timer).to_have_text(re.compile(r"\d{1,2}:\d{2}"))

# User Story-4: Vad ska knappen "Nu är mötet slut" användas till egentligen?
# Scenario-4:
# Playwright-4:
def test_daily_standup_end(page: Page):
    page.goto(url, timeout=5000)
