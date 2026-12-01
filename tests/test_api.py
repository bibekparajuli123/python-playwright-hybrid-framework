from playwright.sync_api import expect

def test_get_booking_details(playwright):
    # 1. Create an API request context
    request = playwright.request.new_context(base_url="https://restful-booker.herokuapp.com")
    
    # 2. Make a GET request to fetch booking ID 1
    response = request.get("/booking/1")
    
    # 3. Verify the status code is 200
    expect(response).to_be_ok()
    
    # 4. Parse the JSON response and check the data
    booking_data = response.json()
    print(f"\nBooking Data: {booking_data}")
    
    # Verify it has the expected keys
    assert "firstname" in booking_data
    assert "lastname" in booking_data

    
def test_get_invalid_booking(playwright):
    request = playwright.request.new_context(base_url="https://restful-booker.herokuapp.com")
    
    # Request a booking that doesn't exist
    response = request.get("/booking/99999")
    
    # Verify the API returns a 404 Not Found
    assert response.status in [404, 418], f"Expected 404/418, but got {response.status}"
    
    print(f"\nInvalid booking correctly rejected with status: {response.status}")

    request.dispose()