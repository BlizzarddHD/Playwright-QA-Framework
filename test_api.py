# API/Backend Testing. Bypassing the browser to test server communication and verification of JSON data.

from playwright.sync_api import Playwright

def test_api_create_user(playwright: Playwright):
    """
    LABEL: API Testing (Integration Layer)
    PURPOSE: Verifies backend server communication without spinning up a browser.
    """
    print("\nSending POST request to create a new user...")
    
    api_request_context = playwright.request.new_context(
        extra_http_headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    )
    
    response = api_request_context.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={
            "title": "QA Engineer",
            "body": "Automation Expert",
            "userId": 1
        }
    )
    
    assert response.status == 201
    
    response_json = response.json()
    assert response_json["title"] == "QA Engineer"
    assert response_json["body"] == "Automation Expert"
    
    api_request_context.dispose()
    print("API Success! Data processed on the backend with Status Code 201.")