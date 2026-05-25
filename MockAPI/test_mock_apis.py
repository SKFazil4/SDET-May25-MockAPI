from asyncio import wait_for

import pytest
from playwright.sync_api import Page, expect, Route, Response

def test_mock_api_playwright_tutorial(page:Page):
    def handle_route(route: Route):
        response = route.fetch()
        data = response.json()
        data.append({"name": "StarFruit", "id": 23})
        route.fulfill(
            response=response,
            json=data
        )

    page.route("**/api/v1/fruits", handle_route)
    page.goto("https://demo.playwright.dev/api-mocking/")

    expect(page.get_by_text("StarFruit")).to_be_visible()

@pytest.mark.smoke
def test_mock_api_tools_qa(page:Page):
    def handle_route(route:Route):
        response = route.fetch()
        data = response.json()
        json_data={
            "isbn": "9781440325862",
            "title": "Docker Guide",
            "subTitle": "Docker Introduction",
            "author": "Richard Goldman",
            "publish_date": "2026-03-04T08:48:39.000Z",
            "publisher": "Remi Media",
            "pages": 150,
            "description": "This pocket guide is the perfect on-the-job companion to Docker, the distributed version control system. It provides a compact, readable introduction to Docker for new users, as well as a reference to common commands and procedures for those of you with Docker exp",
            "website": "http://chimera.labs.oreilly.com/books/1230000000561/index.html"
        }
        data["books"].append(json_data)

        # route.fulfill(json={"books":[]})
        route.abort()


    page.route("**/BookStore/v1/Books",handle_route)

    page.goto("https://demoqa.com/books")
    expect(page.get_by_text("Docker Guide", exact=True)).to_be_visible()
    page.wait_for_timeout(7000)
