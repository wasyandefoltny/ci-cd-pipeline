Feature: Login form

  Scenario: Successful login
    When I enter username "student" and password "demo123"
    Then I should see "Login successful"

  Scenario: Invalid password
    When I enter username "student" and password "wrong"
    Then I should see "Invalid credentials"

  Scenario: Empty credentials
    When I submit the empty login form
    Then I should see "Please fill in all fields"
