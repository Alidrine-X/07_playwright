# Smoke-test av "Agile helper"
#
import re
from playwright.sync_api import Page, expect

# tar emot (Playwrights objekt Page som) en fixture => page: är ett object av typen Page,
# dvs. klassen Page. Den innehåller de metoder som klassen Page har.
# tex metoden goto

def test_has_title(page: Page):
    # ge högre timeout för "goto", det kan ta tid, särskilt första gången sidan laddas.
    page.goto("https://lejonmanen.github.io/agile-helper/", timeout=5000)
    # timeout

    # Expect a title "to contain" a substring.
    #¤ Men när sidan väl är laddad, finns det för det mesta ingen anledning att vänta länge
    expect(page).to_have_title(re.compile("Agile helper"), timeout=200)


# page-objektet motsvarar en flik i webläsaren
# olika testfall öppnar olika flikar i webläsaren
# page-objektet som öppnas på rad 12 är det som kollas i expect att den ska ha titeln
# "Agile helper"

